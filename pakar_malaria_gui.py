import tkinter as tk
from tkinter import ttk, messagebox

# --- LOGIKA SISTEM PAKAR (PENGGANTI PROLOG) ---

class MalariaExpertSystem:
    def __init__(self):
        # Database Gejala dan Penyakit (Fakta)
        self.data_penyakit = {
            "Malaria Tertiana": ["nyeri_otot", "muntah", "kejang"],
            "Malaria Quartana": ["nyeri_otot", "menggigil", "tidak_enak_badan"],
            "Malaria Tropika": ["keringat_dingin", "sakit_kepala", "mimisan", "mual"],
            "Malaria Pernisiosa": ["menggigil", "tidak_enak_badan", "demam", "mimisan", "mual"]
        }
        
        # Teks Pertanyaan (Aturan pertanyaan)
        self.pertanyaan_teks = {
            "nyeri_otot": "Apakah Anda merasa nyeri otot?",
            "muntah": "Apakah Anda muntah-muntah?",
            "kejang": "Apakah Anda mengalami kejang-kejang?",
            "menggigil": "Apakah Anda sering menggigil?",
            "tidak_enak_badan": "Apakah Anda merasa tidak enak badan?",
            "keringat_dingin": "Apakah Anda mengalami keringat dingin?",
            "sakit_kepala": "Apakah Anda sering sakit kepala?",
            "mimisan": "Apakah Anda sering mimisan?",
            "mual": "Apakah Anda merasa mual?",
            "demam": "Apakah Anda demam?"
        }
        
        # Daftar semua gejala unik untuk ditanyakan
        self.daftar_gejala = list(self.pertanyaan_teks.keys())
        self.gejala_user = {} # Menyimpan jawaban Ya/Tidak

# --- ANTARMUKA GUI (TKINTER) ---

class MalariaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosis Penyakit Malaria")
        self.pakar = MalariaExpertSystem()
        self.index_gejala = 0

        # Inisialisasi frame utama
        self.mainframe = ttk.Frame(root, padding="10 10 20 20")
        self.mainframe.grid(column=0, row=0, sticky=(tk.N, tk.W, tk.E, tk.S))
        
        # Widgets
        ttk.Label(self.mainframe, text="Aplikasi Diagnosa Penyakit Malaria", 
                  font=("Arial", 16, "bold")).grid(column=0, row=0, columnspan=3, pady=10)
        
        ttk.Label(self.mainframe, text="Kolom Pertanyaan:").grid(column=0, row=1, sticky=tk.W)
        
        self.kotak_pertanyaan = tk.Text(self.mainframe, height=4, width=45, state=tk.DISABLED, font=("Arial", 11))
        self.kotak_pertanyaan.grid(column=0, row=2, columnspan=3, pady=5)
        
        self.no_btn = ttk.Button(self.mainframe, text="Tidak", state=tk.DISABLED, command=lambda: self.proses_jawaban(False))
        self.no_btn.grid(column=1, row=3, sticky=(tk.W, tk.E))
        
        self.yes_btn = ttk.Button(self.mainframe, text="Ya", state=tk.DISABLED, command=lambda: self.proses_jawaban(True))
        self.yes_btn.grid(column=2, row=3, sticky=(tk.W, tk.E))
        
        self.start_btn = ttk.Button(self.mainframe, text="Mulai Diagnosa", command=self.mulai_diagnosa)
        self.start_btn.grid(column=1, row=4, columnspan=2, sticky=(tk.W, tk.E), pady=10)

    def update_text(self, pesan):
        self.kotak_pertanyaan.config(state=tk.NORMAL)
        self.kotak_pertanyaan.delete('1.0', tk.END)
        self.kotak_pertanyaan.insert(tk.END, pesan)
        self.kotak_pertanyaan.config(state=tk.DISABLED)

    def mulai_diagnosa(self):
        self.index_gejala = 0
        self.pakar.gejala_user = {}
        self.start_btn.config(state=tk.DISABLED)
        self.no_btn.config(state=tk.NORMAL)
        self.yes_btn.config(state=tk.NORMAL)
        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.index_gejala < len(self.pakar.daftar_gejala):
            kode_gejala = self.pakar.daftar_gejala[self.index_gejala]
            teks = self.pakar.pertanyaan_teks[kode_gejala]
            self.update_text(teks)
        else:
            self.selesai_diagnosa()

    def proses_jawaban(self, nilai):
        kode_gejala = self.pakar.daftar_gejala[self.index_gejala]
        self.pakar.gejala_user[kode_gejala] = nilai
        self.index_gejala += 1
        self.tampilkan_pertanyaan()

    def selesai_diagnosa(self):
        hasil = []
        gejala_aktif = [g for g, v in self.pakar.gejala_user.items() if v is True]
        
        for penyakit, syarat in self.pakar.data_penyakit.items():
            # Cek apakah semua syarat gejala penyakit terpenuhi oleh jawaban user
            if all(s in gejala_aktif for s in syarat):
                hasil.append(penyakit)
        
        if hasil:
            msg = "Berdasarkan gejala, Anda kemungkinan mengidap:\n- " + "\n- ".join(hasil)
        else:
            msg = "Gejala tidak mencukupi untuk mendiagnosa jenis Malaria spesifik."
            
        self.update_text("Diagnosa Selesai.")
        messagebox.showinfo("Hasil Diagnosa", msg)
        
        # Reset tombol
        self.start_btn.config(state=tk.NORMAL)
        self.no_btn.config(state=tk.DISABLED)
        self.yes_btn.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = MalariaApp(root)
    root.mainloop()