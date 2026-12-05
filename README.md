# Sistem Rekomendasi Smartphone Berbasis Pengetahuan

Tugas Kelompok Sub-CLO 12.2.1 mata kuliah Sistem Pemberi Rekomendasi (CAK4TBB3), kelas BS1IF-47-GAB02.

Kelompok 3:

| Nama | NIM |
|---|---|
| Daffa Irsandy Putra | 103012300338 |
| Alvito Buana | 103012300232 |
| Zweta Lathifah Kus Aliyyah | 103012300107 |
| Muhammad Ragil | 103012300015 |
| Laili Faisa Dwi Cahyarini | 103012300431 |

## Ringkasan

Aplikasi terminal yang merekomendasikan smartphone dengan pendekatan
*knowledge-based* (constraint-based). Pengetahuan disimpan sebagai 13 aturan
IF-THEN di `knowledge_base.py`. Pengguna menjawab 5 pertanyaan (budget,
kebutuhan utama, merek, NFC, 5G), lalu sistem:

1. mengaktifkan aturan yang kondisinya cocok dengan jawaban,
2. membuang HP di atas budget (R1, syarat keras),
3. memberi skor = jumlah aturan lunak (R2–R13) yang terpenuhi,
4. menampilkan 5 HP teratas beserta aturan yang terpenuhi `[v]` dan tidak `[x]`.

## Menjalankan

Butuh Python 3.8 ke atas, tanpa pustaka tambahan.

```
python main.py
```

## Struktur

```
data/smartphone.csv   katalog 30 smartphone (harga perkiraan, juta rupiah)
knowledge_base.py     basis aturan R1–R13
engine.py             mesin inferensi (aktivasi aturan, cek syarat, skor, urutan)
main.py               antarmuka tanya-jawab di terminal
laporan/              sumber LaTeX laporan dan PDF-nya
```

## Daftar aturan

| ID | IF | THEN |
|---|---|---|
| R1 | budget = B | harga ≤ B (syarat keras) |
| R2 | kebutuhan = gaming | performa = tinggi |
| R3 | kebutuhan = gaming | RAM ≥ 8 GB |
| R4 | kebutuhan = gaming | refresh rate ≥ 120 Hz |
| R5 | kebutuhan = fotografi | kamera ≥ 50 MP |
| R6 | kebutuhan = fotografi | storage ≥ 256 GB |
| R7 | kebutuhan = baterai | baterai ≥ 5500 mAh |
| R8 | kebutuhan = kerja | RAM ≥ 8 GB |
| R9 | kebutuhan = kerja | storage ≥ 256 GB |
| R10 | kebutuhan = harian | RAM ≥ 4 GB |
| R11 | merek diisi | merek = pilihan |
| R12 | NFC wajib | NFC = ya |
| R13 | 5G wajib | 5G = ya |
