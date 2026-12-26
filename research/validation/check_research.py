"""Check Stage 02 research artifacts offline. No product code or external commands."""
import argparse
import csv
import re
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
from contrast_study import study

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT.parent / "review" / "reference-index.csv"
VIEW = ROOT / "skill-research" / "complete-skill-inventory.md"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rows(path, columns):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        records = list(csv.reader(stream, strict=True))
    require(len(records) >= 2, f"{path}: no data")
    for i, row in enumerate(records, 1):
        require(len(row) == columns and all(x.strip() for x in row), f"{path}:{i} malformed")
    keys = records[0]
    require(len(set(keys)) == columns, f"{path}: duplicate header")
    return [dict(zip(keys, data)) for data in records[1:]]


def unique(records, key):
    require(len({row[key] for row in records}) == len(records), f"duplicate {key}")


def render(skills):
    lines = [
        "# Inventaris kapabilitas dan cakupan sumber",
        "",
        "[Indeks lengkap](../../review/reference-index.csv) memuat 311 jalur berversi. "
        "[Metode hitung](../evidence/repository-snapshots.md) memisahkan fixture, prinsip, playbook dan pola.",
        "",
        f"Tabel ini merangkum {len(skills)} entri terpilih yang membantu menilai penetapan syarat, "
        "implementasi, pemeriksaan dan pemulihan sesi. Pilihan ini tidak mewakili seluruh katalog setiap penerbit. "
        "Detail kondisi gagal, konteks, lisensi dan keterbatasan ada di [CSV sumber](skill-inventory.csv). "
        "N/V pada portabilitas berarti belum diuji.",
        "",
        "Setelah mengubah CSV jalankan `python research/validation/check_research.py --render` dari root repo.",
        "",
        "| ID | Referensi | Jenis | Masukan → hasil | Cara memeriksa |",
        "|---|---|---|---|---|",
    ]
    for row in skills:
        label = row["Original Name"]
        ref = row["Evidence"]
        lines.append(
            f"| `{row['Skill ID']}` | [{label}]({ref}) | {row['Implementation']} | "
            f"{row['Input']} → {row['Output']} | {row['Verification']} |"
        )
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render", action="store_true", help="refresh the Markdown inventory")
    args = parser.parse_args()
    index = rows(INDEX, 7)
    unique(index, "url")
    indexed = {row["url"] for row in index}
    for row in index:
        sha = row["revisi"]
        require(re.fullmatch("[a-f0-9]{40}", sha) and sha in row["url"], row["path"])
        require(row["jenis"] == "pola" or row["url"].endswith("/" + row["path"]), row["url"])
    counts = Counter((r["sumber"], r["snapshot"], r["jenis"]) for r in index)
    for version, expected in (("rujukan", (34, 29, 37, 12, 18)), ("pembanding", (74, 63, 39, 22, 24))):
        tally = [counts[(name, version, "SKILL.md")] for name in ("GStack", "PStack", "Matt Pocock")]
        tally.append(counts[("PStack", version, "playbook")])
        tally.append(sum(r["snapshot"] == version and r["path"].startswith("pstack/skills/principle-")
                         for r in index))
        require(tuple(tally) == expected, f"snapshot mismatch: {tally}")
    require(len(index) == 311 and counts["Karpathy", "rujukan", "pola"] == 1, "index mismatch")

    skills = rows(ROOT / "skill-research/skill-inventory.csv", 20)
    require(len(skills) == 21, "inventory scope: review counts before changing the selection")
    unique(skills, "Skill ID")
    for row in skills:
        link = row["Evidence"].split("#")[0]
        require(link in indexed and row["Revision"] in link, row["Skill ID"])
        if row["Source"] == "karpathy/llm-wiki":
            require(row["License"] == "N/V", "gist license unsupported")
    view = render(skills)
    if args.render:
        VIEW.write_text(view, encoding="utf-8", newline="\n")
    require(VIEW.read_text(encoding="utf-8") == view, "Markdown inventory drift: use --render")
    scores = rows(ROOT / "comparative-analysis/scoring-matrix.csv", 6)
    unique(scores, "Engineering Dimension")
    require(len(scores) == 9 and all(row["Candice"] == "N/V" for row in scores), "invalid scores")
    require(all(value == "N/V" for row in scores for key, value in row.items()
                if key != "Engineering Dimension"), "scores need evidence")
    claims = rows(ROOT / "evidence/claim-evidence-matrix.csv", 5)
    unique(claims, "Claim ID")
    require({r["Claim ID"] for r in claims} == {f"C{i:03d}" for i in range(1, 46)}, "claim set")
    require({r["Claim ID"] for r in claims if r["Verification Status"] == "Hypothesis"} ==
            {"C005", "C006", "C039"}, "hypothesis labels")
    for row in claims:
        ref = row["Source Reference"]
        if row["Verification Status"] == "Hypothesis":
            require((ROOT / "evidence" / ref).is_file(), ref)
        elif "/blob/" in ref:
            require(re.search(r"/blob/[a-f0-9]{40}/.+#L\d+-L\d+$", ref), ref)
        else:
            require(ref.startswith("https://"), ref)

    links = 0
    for doc in [*ROOT.rglob("*.md"), INDEX.parent / "INDEPENDENT_REVIEW.md"]:
        body = doc.read_text(encoding="utf-8")
        for ref in re.findall(r"\]\(([^)]+)\)", body):
            if not ref.startswith("https://"):
                require((doc.parent / ref.split("#")[0]).exists(), f"{doc.name}: broken {ref}")
                links += 1
        require(not re.search(r"[ \t]+$", body, re.M), f"{doc.name}: trailing whitespace")
    review = (ROOT / "review/REVISION_TRACEABILITY.md").read_text(encoding="utf-8")
    require(re.findall(r"^\| (\d+) \|", review, re.M) == [str(i) for i in range(1, 14)], "13 revisions")
    catalog = (ROOT / "product-design/proposed-skill-catalog.md").read_text(encoding="utf-8")
    require(len(set(re.findall(r"^\| `(candice-[a-z]+)`", catalog, re.M))) == 6, "skill catalog")
    require(not (ROOT / "governance/governance/risk-assessment.md").exists(), "duplicate risk file")
    require([(n, passed, old) for _, n, passed, old in study()] ==
            [(2, 7, True), (3, 3, False), (4, 1, False), (5, 0, False)], "contrast study")
    print(f"OK: {len(index)} paths | {len(skills)} skill rows synced | {len(scores)} x 6 scores | "
          f"{len(claims)} claims | {links} local links | 13 revisions | 6 proposals | 4 study cases")


if __name__ == "__main__":
    main()
