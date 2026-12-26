"""Eksperimen sintetis Stage 02. Tidak menjalankan agen, produk, atau kode repo lain."""
from itertools import product

# Oracle terpisah. Kolom terakhir merupakan jawaban spesifikasi baru.
# Biaya kirim gratis untuk belanja reguler minimal 100000, tidak untuk area khusus.
CASES = (
    (99_999, False, False),
    (100_001, False, True),
    (100_000, False, True),
    (100_001, True, False),
    (150_000, True, False),
)
LEVELS = (
    ("Dua tes lama", 2),
    ("Tambah nilai tepat di batas", 3),
    ("Tambah pengecualian area khusus", 4),
    ("Tambah kontrol area khusus pada 150000", 5),
)


def candidate(amount, special, threshold, policy):
    """Dua belas variasi kecil. Sebagian sengaja salah pada kasus yang jarang diuji."""
    if not special:
        return amount >= threshold
    return {
        "never": False,
        "always": True,
        "same": amount >= threshold,
        "leak_at_150k": amount >= 150_000,
    }[policy]


def study():
    variants = list(product((99_999, 100_000, 100_001), ("never", "always", "same", "leak_at_150k")))
    correct = (100_000, "never")
    previous = (100_001, "never")
    for name, count in LEVELS:
        passed = [v for v in variants if all(
            candidate(amount, special, *v) == expected
            for amount, special, expected in CASES[:count]
        )]
        if correct not in passed:
            raise ValueError("Implementasi acuan tertolak")
        yield name, count, len(passed) - 1, previous in passed


if __name__ == "__main__":
    for name, tests, survived, old in study():
        print(f"{name} | {tests} kasus | {survived}/11 varian salah lolos | aturan lama lolos = {old}")
