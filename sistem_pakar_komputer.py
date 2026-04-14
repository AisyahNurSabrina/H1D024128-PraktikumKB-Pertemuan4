"""
SISTEM PAKAR DIAGNOSA KERUSAKAN KOMPUTER/LAPTOP
================================================
Mata Kuliah  : Kecerdasan Buatan
Pertemuan    : 4 - Praktikum Sistem Pakar
Metode       : Forward Chaining dengan sesi tanya jawab (iya/tidak)
"""

# ============================================================
# KNOWLEDGE BASE
# Struktur Dictionary: kerusakan -> gejala & solusi
# ============================================================

KNOWLEDGE_BASE = {
    "RAM_RUSAK": {
        "nama": "RAM Rusak / Bermasalah",
        "gejala": [
            "Apakah komputer sering restart sendiri tanpa sebab?",
            "Apakah muncul layar biru (Blue Screen of Death / BSOD)?",
            "Apakah komputer sering freeze atau hang tiba-tiba?",
            "Apakah terdengar bunyi beep panjang saat komputer dinyalakan?",
            "Apakah aplikasi sering crash atau berhenti mendadak?",
            "Apakah performa komputer terasa sangat lambat?",
        ],
        "threshold": 2,
        "solusi": [
            "Matikan komputer dan lepas RAM dari slot-nya.",
            "Bersihkan pin kuning RAM menggunakan penghapus pensil dengan lembut.",
            "Pasang kembali RAM dan pastikan terkunci di kedua sisi.",
            "Jika ada 2 slot, coba pasang di slot lain untuk pengujian.",
            "Jalankan Windows Memory Diagnostic (ketik 'mdsched' di Run).",
            "Jika masih bermasalah, ganti RAM dengan yang baru.",
        ],
    },
    "OVERHEAT": {
        "nama": "Overheat (Prosesor Terlalu Panas)",
        "gejala": [
            "Apakah komputer mati mendadak setelah digunakan beberapa saat?",
            "Apakah kipas komputer berputar sangat kencang dan berisik?",
            "Apakah bodi komputer atau laptop terasa sangat panas?",
            "Apakah komputer restart sendiri saat menjalankan program berat?",
            "Apakah performa komputer terasa sangat lambat?",
            "Apakah komputer sering freeze atau hang tiba-tiba?",
        ],
        "threshold": 2,
        "solusi": [
            "Matikan komputer dan biarkan dingin selama 15-30 menit.",
            "Bersihkan debu di dalam casing menggunakan kaleng udara bertekanan.",
            "Pastikan ventilasi udara tidak tertutup (jangan di atas kasur/karpet).",
            "Periksa apakah thermal paste di atas prosesor sudah kering, ganti jika perlu.",
            "Tambahkan kipas casing jika sirkulasi udara kurang.",
            "Gunakan laptop cooler jika menggunakan laptop.",
        ],
    },
    "VGA_BERMASALAH": {
        "nama": "VGA / Kartu Grafis Bermasalah",
        "gejala": [
            "Apakah layar menampilkan kotak-kotak atau artefak visual aneh?",
            "Apakah layar tiba-tiba menjadi hitam saat digunakan?",
            "Apakah warna pada layar terlihat tidak normal atau berubah-ubah?",
            "Apakah resolusi layar tidak bisa diubah ke ukuran yang diinginkan?",
            "Apakah driver VGA sering crash atau tidak terdeteksi?",
            "Apakah game atau aplikasi grafis sering crash mendadak?",
        ],
        "threshold": 2,
        "solusi": [
            "Update atau reinstall driver VGA dari website resmi (NVIDIA/AMD/Intel).",
            "Periksa koneksi kabel antara VGA card dan monitor.",
            "Bersihkan slot PCIe dan pasang kembali VGA card dengan kuat.",
            "Coba gunakan monitor lain untuk memastikan bukan masalah monitor.",
            "Gunakan DDU (Display Driver Uninstaller) untuk bersihkan driver lama.",
            "Jika kerusakan hardware, bawa ke teknisi untuk pengecekan lebih lanjut.",
        ],
    },
    "HARDDISK_CORRUPT": {
        "nama": "Harddisk / SSD Corrupt atau Rusak",
        "gejala": [
            "Apakah komputer sangat lama saat proses booting?",
            "Apakah muncul pesan error seperti 'Disk Read Error'?",
            "Apakah ada file yang tiba-tiba hilang atau tidak bisa dibuka?",
            "Apakah terdengar bunyi klik-klik dari dalam komputer?",
            "Apakah Windows sering meminta CHKDSK saat startup?",
            "Apakah proses instalasi program sering gagal di tengah jalan?",
        ],
        "threshold": 2,
        "solusi": [
            "Jalankan CHKDSK: buka CMD sebagai admin, ketik 'chkdsk C: /f /r' lalu restart.",
            "Segera backup data penting ke drive lain atau cloud storage.",
            "Gunakan CrystalDiskInfo untuk memeriksa kesehatan harddisk.",
            "Jalankan S.M.A.R.T. test melalui BIOS untuk diagnosa lebih dalam.",
            "Hindari mematikan komputer paksa (tekan tombol power langsung).",
            "Jika bad sector parah, pertimbangkan untuk mengganti harddisk/SSD.",
        ],
    },
    "PSU_LEMAH": {
        "nama": "Power Supply Unit (PSU) Lemah / Rusak",
        "gejala": [
            "Apakah komputer sama sekali tidak mau menyala?",
            "Apakah komputer mati mendadak saat menjalankan program berat?",
            "Apakah komputer restart sendiri saat beban kerja tinggi?",
            "Apakah beberapa komponen seperti USB tidak terdeteksi?",
            "Apakah lampu indikator power berkedip-kedip?",
            "Apakah terdengar bunyi beep saat komputer dinyalakan?",
        ],
        "threshold": 2,
        "solusi": [
            "Periksa kabel power dari stop kontak ke PSU, pastikan terhubung kuat.",
            "Cek saklar di belakang PSU (I = ON, O = OFF).",
            "Ganti kabel power dengan kabel lain untuk memastikan bukan masalah kabel.",
            "Uji PSU menggunakan PSU tester untuk memverifikasi output daya.",
            "Pastikan semua konektor power terpasang kuat ke motherboard dan komponen.",
            "Jika PSU sudah berumur lebih dari 5 tahun, pertimbangkan menggantinya.",
        ],
    },
    "MOTHERBOARD_RUSAK": {
        "nama": "Motherboard Bermasalah",
        "gejala": [
            "Apakah komputer sama sekali tidak mau menyala?",
            "Apakah beberapa komponen seperti USB atau audio tidak berfungsi?",
            "Apakah tanggal dan waktu di komputer selalu reset ke awal?",
            "Apakah komputer sering restart sendiri tanpa sebab?",
            "Apakah terdengar bunyi beep berulang saat dinyalakan?",
            "Apakah ada komponen yang tidak terdeteksi di Device Manager?",
        ],
        "threshold": 2,
        "solusi": [
            "Reset BIOS dengan cara melepas baterai CMOS selama 10-15 menit.",
            "Periksa apakah ada kapasitor yang menggelembung pada motherboard.",
            "Pastikan semua konektor power dan data terpasang dengan benar.",
            "Update firmware BIOS ke versi terbaru dari website produsen.",
            "Bawa ke teknisi profesional karena perbaikan motherboard cukup kompleks.",
            "Jika kerusakan parah, pertimbangkan penggantian motherboard.",
        ],
    },
    "VIRUS_MALWARE": {
        "nama": "Infeksi Virus / Malware",
        "gejala": [
            "Apakah performa komputer tiba-tiba sangat lambat tanpa sebab jelas?",
            "Apakah sering muncul iklan popup yang tidak diinginkan?",
            "Apakah ada program asing yang terbuka sendiri?",
            "Apakah homepage browser berubah sendiri tanpa Anda ubah?",
            "Apakah penggunaan CPU atau RAM sangat tinggi padahal tidak ada program berat?",
            "Apakah antivirus tidak bisa dibuka atau tiba-tiba nonaktif?",
        ],
        "threshold": 2,
        "solusi": [
            "Jalankan full scan antivirus (Windows Defender atau Malwarebytes).",
            "Boot ke Safe Mode lalu jalankan antivirus dari sana.",
            "Hapus program mencurigakan dari Control Panel > Programs.",
            "Reset browser (Chrome/Firefox/Edge) ke pengaturan default.",
            "Gunakan tools khusus seperti AdwCleaner atau HitmanPro.",
            "Update antivirus dan Windows ke versi terbaru.",
        ],
    },
}

# ============================================================
# MESIN INFERENSI — FORWARD CHAINING
# ============================================================

def mesin_inferensi(jawaban: dict) -> list:
    """
    Mencocokkan jawaban pengguna dengan knowledge base.
    
    Args:
        jawaban: dict berisi {pertanyaan: True/False}
    Returns:
        list hasil diagnosa yang cocok, diurutkan dari confidence tertinggi
    """
    hasil = []

    for kode, data in KNOWLEDGE_BASE.items():
        jumlah_iya = sum(1 for g in data["gejala"] if jawaban.get(g, False))

        if jumlah_iya >= data["threshold"]:
            confidence = round((jumlah_iya / len(data["gejala"])) * 100, 1)
            hasil.append({
                "kode": kode,
                "nama": data["nama"],
                "jumlah_iya": jumlah_iya,
                "confidence": confidence,
                "solusi": data["solusi"],
            })

    hasil.sort(key=lambda x: x["confidence"], reverse=True)
    return hasil

# ============================================================
# SESI TANYA JAWAB
# ============================================================

def tanya_jawab() -> dict:
    """
    Menanyakan semua gejala ke pengguna satu per satu.
    Mengembalikan dict {pertanyaan: True/False}
    """
    jawaban = {}
    semua_pertanyaan = []

    for data in KNOWLEDGE_BASE.values():
        for g in data["gejala"]:
            if g not in semua_pertanyaan:
                semua_pertanyaan.append(g)

    total = len(semua_pertanyaan)
    print(f"\nSistem akan mengajukan {total} pertanyaan.")
    print("Jawab dengan 'iya' atau 'tidak' (boleh disingkat 'i' atau 't').\n")
    print("-" * 60)

    for i, pertanyaan in enumerate(semua_pertanyaan, 1):
        while True:
            jawab = input(f"[{i}/{total}] {pertanyaan}\n>> ").strip().lower()
            if jawab in ("iya", "i", "ya", "y"):
                jawaban[pertanyaan] = True
                break
            elif jawab in ("tidak", "t"):
                jawaban[pertanyaan] = False
                break
            else:
                print("    [!] Jawaban tidak valid. Ketik 'iya' atau 'tidak'.\n")

    return jawaban

# ============================================================
# TAMPILAN OUTPUT
# ============================================================

def tampilkan_header():
    print("\n" + "=" * 60)
    print("    SISTEM PAKAR DIAGNOSA KERUSAKAN KOMPUTER / LAPTOP")
    print("    Metode: Forward Chaining")
    print("=" * 60)
    print("  Jawab setiap pertanyaan dengan 'iya' atau 'tidak'.")
    print("  Sistem akan mendiagnosa berdasarkan jawaban Anda.")
    print("=" * 60)

def tampilkan_hasil(hasil: list, jawaban: dict):
    total_iya = sum(1 for v in jawaban.values() if v)

    print("\n" + "=" * 60)
    print("  HASIL DIAGNOSA")
    print("=" * 60)
    print(f"  Total gejala terdeteksi : {total_iya} gejala\n")

    if not hasil:
        print("  [!] TIDAK DITEMUKAN DIAGNOSA YANG COCOK")
        print("-" * 60)
        print("  Gejala yang Anda alami tidak memenuhi kriteria")
        print("  untuk kerusakan apapun dalam knowledge base.")
        print("\n  Saran:")
        print("  1. Coba ulangi dan jawab pertanyaan lebih teliti.")
        print("  2. Konsultasikan langsung ke teknisi komputer.")
        print("-" * 60)
        return

    print(f"  Ditemukan {len(hasil)} kemungkinan kerusakan:\n")

    for i, item in enumerate(hasil, 1):
        print(f"  {'=' * 56}")
        print(f"  [{i}] {item['nama']}")
        print(f"       Tingkat Kepercayaan : {item['confidence']}%")
        print(f"       Gejala Cocok        : {item['jumlah_iya']} gejala")
        print(f"\n       SOLUSI YANG DISARANKAN:")
        for j, solusi in enumerate(item["solusi"], 1):
            print(f"         {j}. {solusi}")
        print()

    print("=" * 60)
    print("  CATATAN: Hasil ini bersifat estimasi.")
    print("  Untuk kepastian, konsultasikan ke teknisi komputer.")
    print("=" * 60)

# ============================================================
# MAIN PROGRAM
# ============================================================

def main():
    tampilkan_header()

    while True:
        jawaban = tanya_jawab()
        hasil = mesin_inferensi(jawaban)
        tampilkan_hasil(hasil, jawaban)

        print("\nIngin melakukan diagnosa ulang? (iya/tidak)")
        ulang = input(">> ").strip().lower()
        if ulang not in ("iya", "i", "ya", "y"):
            print("\nTerima kasih telah menggunakan Sistem Pakar Diagnosa Komputer.")
            print("Semoga komputer Anda segera pulih!\n")
            break

if __name__ == "__main__":
    main()