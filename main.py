"""Aplikasi CLI sistem rekomendasi smartphone berbasis pengetahuan.

Jalankan:  python main.py
"""

import sys

from engine import muat_katalog, rekomendasi
from knowledge_base import ATURAN_BUDGET, KEBUTUHAN, KETERANGAN_KEBUTUHAN

GARIS = "=" * 64


def tanya(prompt):
    """input() biasa; saat input berasal dari file/pipe, jawaban ikut dicetak."""
    teks = input(prompt).strip()
    if not sys.stdin.isatty():
        print(teks)
    return teks


def tanya_budget():
    while True:
        teks = tanya("[1] Berapa budget maksimal Anda (juta rupiah)? ")
        try:
            budget = float(teks.replace(",", "."))
            if budget > 0:
                return budget
        except ValueError:
            pass
        print("    Masukkan angka, misalnya 3 atau 4,5.")


def tanya_kebutuhan():
    print("[2] Apa kebutuhan utama Anda?")
    for kode, nama in KEBUTUHAN.items():
        print(f"    {kode}. {KETERANGAN_KEBUTUHAN[nama]}")
    while True:
        pilihan = tanya("    Pilih (1-5): ")
        if pilihan in KEBUTUHAN:
            return KEBUTUHAN[pilihan]
        print("    Pilihan tidak tersedia.")


def tanya_merek(daftar_merek):
    print(f"    Merek tersedia: {', '.join(daftar_merek)}")
    while True:
        merek = tanya("[3] Merek favorit (kosongkan jika bebas): ")
        if merek == "":
            return ""
        for m in daftar_merek:
            if m.lower() == merek.lower():
                return m
        print("    Merek tidak ada di katalog.")


def tanya_ya_tidak(prompt):
    while True:
        teks = tanya(prompt + " (y/n): ").lower()
        if teks in ("y", "n"):
            return teks == "y"
        print("    Jawab y atau n.")


def rupiah(juta):
    return f"Rp{juta:.1f} jt".replace(".", ",")


def tampilkan_aturan(jawaban, aktif):
    print("\nAturan yang aktif:")
    print(f"  {ATURAN_BUDGET['id']:<4} IF budget = {rupiah(jawaban['budget'])}"
          f"  THEN {ATURAN_BUDGET['teks']}")
    for r in aktif:
        print(f"  {r['id']:<4} IF {r['jika']}  THEN {r['teks']}")


def tampilkan_hasil(hasil, aktif, katalog, jawaban):
    if not hasil:
        termurah = min(katalog, key=lambda hp: hp["harga_juta"])
        print(f"\nTidak ada HP dengan harga maksimal {rupiah(jawaban['budget'])}.")
        print(f"HP termurah di katalog: {termurah['merek']} {termurah['model']}"
              f" ({rupiah(termurah['harga_juta'])}).")
        return

    if hasil[0]["skor"] < len(aktif):
        print("\nTidak ada HP yang memenuhi semua syarat.")
        print("Syarat dilonggarkan: ditampilkan HP yang paling mendekati.")

    print(f"\nHasil rekomendasi ({len(hasil)} teratas):")
    for i, h in enumerate(hasil, 1):
        hp = h["hp"]
        print(f"\n {i}. {hp['merek']} {hp['model']} - {rupiah(hp['harga_juta'])}")
        print(f"    {hp['ram_gb']:.0f}/{hp['storage_gb']:.0f} GB | "
              f"{hp['kamera_mp']:.0f} MP | {hp['baterai_mah']:.0f} mAh | "
              f"{hp['refresh_hz']:.0f} Hz | {hp['chipset']}")
        print(f"    Skor kecocokan {h['skor']}/{len(aktif)}")
        for r in h["terpenuhi"]:
            print(f"    [v] {r['teks']} ({r['id']})")
        for r in h["gagal"]:
            print(f"    [x] {r['teks']} ({r['id']})")


def main():
    katalog = muat_katalog()
    daftar_merek = sorted({hp["merek"] for hp in katalog})

    print(GARIS)
    print("  SISTEM REKOMENDASI SMARTPHONE (Knowledge-Based, Rule IF-THEN)")
    print(f"  Katalog: {len(katalog)} smartphone")
    print(GARIS)

    while True:
        print("\nJawab pertanyaan berikut.\n")
        jawaban = {
            "budget": tanya_budget(),
            "kebutuhan": tanya_kebutuhan(),
            "merek": tanya_merek(daftar_merek),
            "nfc": tanya_ya_tidak("[4] Wajib ada NFC?"),
            "5g": tanya_ya_tidak("[5] Wajib mendukung 5G?"),
        }
        hasil, aktif = rekomendasi(jawaban, katalog)
        tampilkan_aturan(jawaban, aktif)
        tampilkan_hasil(hasil, aktif, katalog, jawaban)

        print()
        if not tanya_ya_tidak("Cari lagi dengan jawaban lain?"):
            print("Terima kasih.")
            break


if __name__ == "__main__":
    main()
