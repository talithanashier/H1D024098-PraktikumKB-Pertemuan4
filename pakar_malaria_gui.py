# PERCOBAAN 4
# Sistem Pakar Malaria - Berbasis GUI
# Output SESUAI MODUL (halaman 12-15)

import tkinter as tk
from tkinter import ttk, messagebox

# ========== DATABASE PENYAKIT DAN GEJALA ==========
# Daftar penyakit (sesuai modul halaman 11)
penyakit_list = ["Malaria Tertiana", "Malaria Quartana", "Malaria Tropika", "Malaria Pernisiosa"]

# Relasi gejala dengan penyakit (sesuai modul halaman 11)
# gejala(gejala, penyakit)
gejala_penyakit = {
    "nyeri_otot": ["Malaria Tertiana", "Malaria Quartana"],
    "muntah": ["Malaria Tertiana"],
    "kejang": ["Malaria Tertiana"],
    "menggigil": ["Malaria Quartana", "Malaria Pernisiosa"],
    "tidak_enak_badan": ["Malaria Quartana", "Malaria Pernisiosa"],
    "keringat_dingin": ["Malaria Tropika"],
    "sakit_kepala": ["Malaria Tropika"],
    "mimisan": ["Malaria Tropika", "Malaria Pernisiosa"],
    "mual": ["Malaria Tropika", "Malaria Pernisiosa"],
    "demam": ["Malaria Pernisiosa"]
}

# Daftar pertanyaan untuk setiap gejala (sesuai modul halaman 11)
pertanyaan_dict = {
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

# Daftar semua gejala (untuk iterasi)
semua_gejala = list(pertanyaan_dict.keys())

# ========== VARIABEL GLOBAL ==========
jawaban_gejala = {}  # menyimpan jawaban user {gejala: True/False}
index_gejala = 0     # indeks gejala yang sedang ditanyakan
current_gejala = ""  # gejala yang sedang ditanyakan

# ========== FUNGSI DIAGNOSA ==========
def diagnosa_penyakit():
    """Mendiagnosis penyakit berdasarkan jawaban user"""
    penyakit_terdeteksi = []
    
    for penyakit in penyakit_list:
        # Ambil daftar gejala yang diperlukan untuk penyakit ini
        gejala_diperlukan = [g for g, p in gejala_penyakit.items() if penyakit in p]
        
        # Cek apakah semua gejala terpenuhi
        semua_ada = True
        for gejala in gejala_diperlukan:
            if not jawaban_gejala.get(gejala, False):
                semua_ada = False
                break
        
        if semua_ada and gejala_diperlukan:
            penyakit_terdeteksi.append(penyakit)
    
    return penyakit_terdeteksi

def tampilkan_hasil():
    """Menampilkan hasil diagnosis"""
    hasil = diagnosa_penyakit()
    
    if hasil:
        messagebox.showinfo("Hasil Diagnosis", f"Anda terdeteksi penyakit:\n{', '.join(hasil)}")
    else:
        messagebox.showinfo("Hasil Diagnosis", "Tidak terdeteksi penyakit malaria.")

def proses_jawaban(jawab):
    """Memproses jawaban user (Ya/Tidak)"""
    global index_gejala, current_gejala
    
    # Simpan jawaban
    jawaban_gejala[current_gejala] = jawab
    
    # Lanjut ke gejala berikutnya
    index_gejala += 1
    
    if index_gejala < len(semua_gejala):
        # Masih ada gejala, tampilkan pertanyaan berikutnya
        current_gejala = semua_gejala[index_gejala]
        kotak_pertanyaan.config(state=tk.NORMAL)
        kotak_pertanyaan.delete(1.0, tk.END)
        kotak_pertanyaan.insert(tk.END, pertanyaan_dict[current_gejala])
        kotak_pertanyaan.config(state=tk.DISABLED)
    else:
        # Semua gejala sudah ditanyakan, tampilkan hasil
        kotak_pertanyaan.config(state=tk.NORMAL)
        kotak_pertanyaan.delete(1.0, tk.END)
        kotak_pertanyaan.insert(tk.END, "Diagnosa selesai! Klik 'Hasil Diagnosa' untuk melihat hasil.")
        kotak_pertanyaan.config(state=tk.DISABLED)
        
        # Aktifkan tombol hasil diagnosa
        hasil_btn.config(state=tk.NORMAL)
        
        # Nonaktifkan tombol Ya/Tidak
        yes_btn.config(state=tk.DISABLED)
        no_btn.config(state=tk.DISABLED)

def mulai_diagnosa():
    """Memulai proses diagnosa (reset dan mulai dari awal)"""
    global jawaban_gejala, index_gejala, current_gejala
    
    # Reset semua variabel
    jawaban_gejala = {}
    index_gejala = 0
    current_gejala = semua_gejala[0]
    
    # Reset tombol
    start_btn.config(state=tk.DISABLED)
    yes_btn.config(state=tk.NORMAL)
    no_btn.config(state=tk.NORMAL)
    hasil_btn.config(state=tk.DISABLED)
    
    # Tampilkan pertanyaan pertama
    kotak_pertanyaan.config(state=tk.NORMAL)
    kotak_pertanyaan.delete(1.0, tk.END)
    kotak_pertanyaan.insert(tk.END, pertanyaan_dict[current_gejala])
    kotak_pertanyaan.config(state=tk.DISABLED)

def reset_dan_mulai():
    """Reset dan mulai diagnosa baru"""
    mulai_diagnosa()

# ========== MEMBUAT GUI (Sesuai modul halaman 12) ==========

# Inisialisasi window utama
root = tk.Tk()
root.title("Sistem Pakar Diagnosis Penyakit Malaria")
root.geometry("500x350")
root.resizable(False, False)

# Inisialisasi frame utama (sesuai modul)
mainframe = ttk.Frame(root, padding="3 3 12 12")
mainframe.grid(column=0, row=0, sticky=(tk.N, tk.W, tk.E, tk.S))
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

# Membuat widget yang diperlukan (sesuai modul halaman 12)
# Label judul
judul_label = ttk.Label(mainframe, text="Aplikasi Diagnosa Penyakit Malaria", font=("Arial", 16))
judul_label.grid(column=0, row=0, columnspan=3, pady=10)

# Label "Kolom Pertanyaan:"
label_pertanyaan = ttk.Label(mainframe, text="Kolom Pertanyaan:")
label_pertanyaan.grid(column=0, row=1, sticky=tk.W, pady=(10, 0))

# Text box untuk pertanyaan (sesuai modul: height=4, width=40)
kotak_pertanyaan = tk.Text(mainframe, height=4, width=40, state=tk.DISABLED, wrap=tk.WORD, font=("Arial", 10))
kotak_pertanyaan.grid(column=0, row=2, columnspan=3, pady=5, padx=5)

# Tombol "Tidak" (sesuai modul)
no_btn = ttk.Button(mainframe, text="Tidak", state=tk.DISABLED, 
                    command=lambda: proses_jawaban(False))
no_btn.grid(column=1, row=3, sticky=(tk.W, tk.E), pady=5, padx=5)

# Tombol "Ya" (sesuai modul)
yes_btn = ttk.Button(mainframe, text="Ya", state=tk.DISABLED, 
                     command=lambda: proses_jawaban(True))
yes_btn.grid(column=2, row=3, sticky=(tk.W, tk.E), pady=5, padx=5)

# Tombol "Mulai Diagnosa" (sesuai modul)
start_btn = ttk.Button(mainframe, text="Mulai Diagnosa", command=mulai_diagnosa)
start_btn.grid(column=1, row=4, columnspan=2, sticky=(tk.W, tk.E), pady=10)

# Tombol "Hasil Diagnosa" (tambahan untuk menampilkan hasil)
hasil_btn = ttk.Button(mainframe, text="Hasil Diagnosa", state=tk.DISABLED, command=tampilkan_hasil)
hasil_btn.grid(column=1, row=5, columnspan=2, sticky=(tk.W, tk.E), pady=5)

# Tombol "Reset" (untuk memulai diagnosa baru tanpa menutup program)
reset_btn = ttk.Button(mainframe, text="Reset", command=reset_dan_mulai)
reset_btn.grid(column=1, row=6, columnspan=2, sticky=(tk.W, tk.E), pady=5)

# Tambah padding ke setiap widget (sesuai modul halaman 12)
for widget in mainframe.winfo_children():
    widget.grid_configure(padx=5, pady=5)

# Menjalankan GUI
if __name__ == "__main__":
    root.mainloop()