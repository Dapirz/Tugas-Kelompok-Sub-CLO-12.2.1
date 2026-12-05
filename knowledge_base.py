"""Basis pengetahuan (knowledge base) sistem rekomendasi smartphone.

Pengetahuan disimpan sebagai aturan IF-THEN:
    IF  <jawaban pengguna memenuhi kondisi>
    THEN <produk harus memenuhi syarat (atribut, operator, nilai)>

Kondisi ditulis sebagai fungsi kecil atas dict jawaban pengguna,
sedangkan syarat (constraint) ditulis sebagai tuple (atribut, operator, nilai).
"""

# Pilihan kebutuhan utama yang ditanyakan ke pengguna
KEBUTUHAN = {
    "1": "harian",
    "2": "gaming",
    "3": "fotografi",
    "4": "baterai",
    "5": "kerja",
}

KETERANGAN_KEBUTUHAN = {
    "harian": "Harian / media sosial",
    "gaming": "Gaming",
    "fotografi": "Fotografi",
    "baterai": "Baterai awet",
    "kerja": "Kerja / multitasking",
}

# Urutan tingkat performa, dipakai untuk operator ">=" pada atribut performa
TINGKAT_PERFORMA = {"rendah": 1, "sedang": 2, "tinggi": 3}

# Aturan budget adalah syarat keras: produk di atas budget tidak pernah ditampilkan.
ATURAN_BUDGET = {
    "id": "R1",
    "jika": "budget = B",
    "maka": ("harga_juta", "<=", "budget"),
    "teks": "Harga tidak melebihi budget",
}

# Aturan lain adalah syarat lunak: dipakai untuk skor kecocokan.
ATURAN = [
    {"id": "R2", "jika": "kebutuhan = gaming",
     "kondisi": lambda j: j["kebutuhan"] == "gaming",
     "maka": ("performa", ">=", "tinggi"), "teks": "Performa chipset tinggi"},
    {"id": "R3", "jika": "kebutuhan = gaming",
     "kondisi": lambda j: j["kebutuhan"] == "gaming",
     "maka": ("ram_gb", ">=", 8), "teks": "RAM minimal 8 GB"},
    {"id": "R4", "jika": "kebutuhan = gaming",
     "kondisi": lambda j: j["kebutuhan"] == "gaming",
     "maka": ("refresh_hz", ">=", 120), "teks": "Layar minimal 120 Hz"},
    {"id": "R5", "jika": "kebutuhan = fotografi",
     "kondisi": lambda j: j["kebutuhan"] == "fotografi",
     "maka": ("kamera_mp", ">=", 50), "teks": "Kamera utama minimal 50 MP"},
    {"id": "R6", "jika": "kebutuhan = fotografi",
     "kondisi": lambda j: j["kebutuhan"] == "fotografi",
     "maka": ("storage_gb", ">=", 256), "teks": "Memori internal minimal 256 GB"},
    {"id": "R7", "jika": "kebutuhan = baterai",
     "kondisi": lambda j: j["kebutuhan"] == "baterai",
     "maka": ("baterai_mah", ">=", 5500), "teks": "Baterai minimal 5500 mAh"},
    {"id": "R8", "jika": "kebutuhan = kerja",
     "kondisi": lambda j: j["kebutuhan"] == "kerja",
     "maka": ("ram_gb", ">=", 8), "teks": "RAM minimal 8 GB"},
    {"id": "R9", "jika": "kebutuhan = kerja",
     "kondisi": lambda j: j["kebutuhan"] == "kerja",
     "maka": ("storage_gb", ">=", 256), "teks": "Memori internal minimal 256 GB"},
    {"id": "R10", "jika": "kebutuhan = harian",
     "kondisi": lambda j: j["kebutuhan"] == "harian",
     "maka": ("ram_gb", ">=", 4), "teks": "RAM minimal 4 GB"},
    {"id": "R11", "jika": "merek dipilih",
     "kondisi": lambda j: j["merek"] != "",
     "maka": ("merek", "==", "merek"), "teks": "Merek sesuai pilihan"},
    {"id": "R12", "jika": "NFC wajib",
     "kondisi": lambda j: j["nfc"],
     "maka": ("nfc", "==", "ya"), "teks": "Punya NFC"},
    {"id": "R13", "jika": "5G wajib",
     "kondisi": lambda j: j["5g"],
     "maka": ("jaringan_5g", "==", "ya"), "teks": "Mendukung 5G"},
]
