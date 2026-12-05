"""Mesin inferensi: mencocokkan aturan dengan jawaban pengguna lalu
menyaring dan mengurutkan katalog smartphone."""

import csv
from pathlib import Path

from knowledge_base import ATURAN, ATURAN_BUDGET, TINGKAT_PERFORMA

KOLOM_ANGKA = ["harga_juta", "ram_gb", "storage_gb", "kamera_mp",
               "baterai_mah", "refresh_hz"]


def muat_katalog(path=None):
    """Membaca data/smartphone.csv menjadi list of dict."""
    path = path or Path(__file__).parent / "data" / "smartphone.csv"
    with open(path, encoding="utf-8") as f:
        katalog = list(csv.DictReader(f))
    for hp in katalog:
        for kolom in KOLOM_ANGKA:
            hp[kolom] = float(hp[kolom])
    return katalog


def aturan_aktif(jawaban):
    """Forward chaining satu langkah: aturan yang kondisinya (IF)
    terpenuhi oleh jawaban pengguna menjadi aktif."""
    return [r for r in ATURAN if r["kondisi"](jawaban)]


def cek_syarat(hp, syarat, jawaban):
    """Mengecek satu syarat (atribut, operator, nilai) pada satu HP."""
    atribut, operator, nilai = syarat
    # Nilai berupa nama jawaban (mis. "budget", "merek") diganti isi jawabannya
    if isinstance(nilai, str) and nilai in jawaban:
        nilai = jawaban[nilai]
    isi = hp[atribut]
    if atribut == "performa":
        isi, nilai = TINGKAT_PERFORMA[isi], TINGKAT_PERFORMA[nilai]
    if operator == "<=":
        return isi <= nilai
    if operator == ">=":
        return isi >= nilai
    return str(isi).lower() == str(nilai).lower()


def rekomendasi(jawaban, katalog, n=5):
    """Mengembalikan (daftar hasil, daftar aturan aktif).

    1. Syarat keras R1: buang HP di atas budget.
    2. Setiap HP diberi skor = jumlah aturan aktif yang terpenuhi.
    3. Urutkan: skor tertinggi dulu; jika skor sama, harga lebih tinggi
       (masih dalam budget) didahulukan.
    """
    aktif = aturan_aktif(jawaban)
    hasil = []
    for hp in katalog:
        if not cek_syarat(hp, ATURAN_BUDGET["maka"], jawaban):
            continue
        terpenuhi = [r for r in aktif if cek_syarat(hp, r["maka"], jawaban)]
        gagal = [r for r in aktif if r not in terpenuhi]
        hasil.append({"hp": hp, "skor": len(terpenuhi),
                      "terpenuhi": terpenuhi, "gagal": gagal})
    hasil.sort(key=lambda h: (h["skor"], h["hp"]["harga_juta"]), reverse=True)
    return hasil[:n], aktif
