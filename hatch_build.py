"""Use the README quick start for the PyPI description at build time."""

from pathlib import Path

from hatchling.metadata.plugin.interface import MetadataHookInterface


class PyPIReadme(MetadataHookInterface):
    def update(self, metadata):
        source = (Path(self.root) / "README.md").read_text(encoding="utf-8")
        guide, marker, _ = source.partition("<!-- end-pypi -->")
        if not marker or not guide.strip():
            raise ValueError("Expected a shared guide ending with <!-- end-pypi --> in README.md")

        repo = metadata["urls"]["Homepage"]
        assets = repo.replace("github.com/", "raw.githubusercontent.com/") + "/main/assets/"
        text = guide.rstrip() + "\n\n" + self.config["footer"]
        # PyPI has no checkout or GitHub section anchors.
        text = text.replace("](#", f"]({repo}#").replace("](LICENSE)", f"]({repo}/blob/main/LICENSE)")
        text = text.replace("](assets/", f"]({assets}")
        metadata["readme"] = {"content-type": "text/markdown", "text": text}
