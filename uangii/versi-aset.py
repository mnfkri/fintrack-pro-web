#!/usr/bin/env python3
"""Beri nomor versi pada CSS dan JS Uangii (landing.css?v=1a2b3c4d).

Nomornya dihitung dari isi file, jadi browser selalu mengambil file baru begitu
isinya berubah. Jalankan setiap kali selesai mengubah CSS atau JS:

    python3 uangii/versi-aset.py          # perbarui nomor
    python3 uangii/versi-aset.py --cek    # hanya periksa
"""
import hashlib
import re
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent
POLA = re.compile(r'((?:href|src)=")((?:\.\./)?[\w-]+\.(?:css|js))(?:\?v=\w+)?(")')
usang = []
for hal in sorted([*AKAR.glob("*.html"), *AKAR.glob("id/*.html")]):
    def beri_versi(m):
        aset = (hal.parent / m[2]).resolve()
        return f"{m[1]}{m[2]}?v={hashlib.sha256(aset.read_bytes()).hexdigest()[:8]}{m[3]}"

    lama = hal.read_text(encoding="utf-8")
    baru = POLA.sub(beri_versi, lama)
    if baru != lama:
        usang.append(str(hal.relative_to(AKAR)))
        if "--cek" not in sys.argv:
            hal.write_text(baru, encoding="utf-8")
print("Perlu diperbarui:" if "--cek" in sys.argv else "Diperbarui:", ", ".join(usang) or "tidak ada")
sys.exit(1 if usang and "--cek" in sys.argv else 0)
