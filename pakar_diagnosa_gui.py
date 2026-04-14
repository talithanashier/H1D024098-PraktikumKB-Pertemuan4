import tkinter as tk  # library GUI
from tkinter import messagebox  # untuk popup hasil

# ================= DATA GEJALA =================
gejala = [
    ("G01", "Apakah komputer sering restart sendiri?"),
    ("G02", "Apakah layar sering muncul blue screen?"),
    ("G03", "Apakah komputer tidak mau menyala?"),
    ("G04", "Apakah terdengar bunyi beep saat booting?"),
    ("G05", "Apakah komputer cepat panas?"),
    ("G06", "Apakah layar tidak tampil?"),
    ("G07", "Apakah kipas sangat berisik?"),
    ("G08", "Apakah harddisk tidak terdeteksi?"),
    ("G09", "Apakah loading sangat lambat?"),
    ("G10", "Apakah file sering corrupt?"),
    ("G11", "Apakah layar bergaris atau muncul artifact?"),
    ("G12", "Apakah komputer mati mendadak?")
]

# ================= KNOWLEDGE BASE =================
knowledge_base = {
    "RAM Rusak": {
        "gejala": ["G01", "G02", "G04"],  # gejala terkait
        "solusi": "Bersihkan pin RAM dengan penghapus, lalu pasang kembali."
    },
    "PSU Lemah": {
        "gejala": ["G03", "G01", "G12"],
        "solusi": "Periksa power supply, cek kabel, dan ganti PSU jika perlu."
    },
    "Overheat Prosesor": {
        "gejala": ["G05", "G07", "G12", "G01"],
        "solusi": "Bersihkan kipas, ganti thermal paste, dan pastikan sirkulasi udara baik."
    },
    "VGA Bermasalah": {
        "gejala": ["G06", "G11", "G02"],
        "solusi": "Cek VGA, bersihkan pin, pasang ulang, atau ganti VGA."
    },
    "Harddisk Corrupt": {
        "gejala": ["G08", "G09", "G10"],
        "solusi": "Backup data penting, cek harddisk, dan ganti jika rusak."
    }
}

# ================= VAR GLOBAL =================
i = 0  # index pertanyaan
gejala_user = []  # menyimpan jawaban "ya"

# ================= FUNGSI TAMPIL PERTANYAAN =================
def tampil():
    if i < len(gejala):  # jika masih ada pertanyaan
        info.config(text=f"Pertanyaan {i + 1} dari {len(gejala)}")  # progress
        label.config(text=gejala[i][1])  # tampilkan pertanyaan
    else:
        hasil()  # jika sudah selesai → tampilkan hasil

# ================= FUNGSI JAWAB =================
def klik(pilih):
    global i
    if pilih:  # jika user klik "Ya"
        gejala_user.append(gejala[i][0])  # simpan kode gejala
    i += 1  # lanjut ke pertanyaan berikutnya
    tampil()

# ================= FUNGSI HASIL DIAGNOSA =================
def hasil():
    hasil_diagnosa = []

    # cek setiap kerusakan di knowledge base
    for nama, data in knowledge_base.items():
        cocok = len(set(gejala_user) & set(data["gejala"]))  # hitung kecocokan
        if cocok >= 2:  # minimal 2 gejala cocok
            hasil_diagnosa.append(
                f"• {nama}\n  Solusi: {data['solusi']}"
            )

    # jika ada hasil
    if hasil_diagnosa:
        pesan = "Berdasarkan gejala yang Anda masukkan:\n\n" + "\n\n".join(hasil_diagnosa)
    else:
        # jika tidak ada yang cocok
        pesan = (
            "Tidak terdeteksi kerusakan spesifik berdasarkan gejala yang Anda masukkan.\n\n"
            "Saran: Periksa perangkat ke teknisi untuk pengecekan lebih lanjut."
        )

    messagebox.showinfo("Hasil Diagnosa", pesan)  # tampilkan popup hasil

    # ubah tampilan setelah selesai
    btn_ya.pack_forget()
    btn_tidak.pack_forget()
    btn_mulai.pack(pady=8)

    info.config(text="Diagnosa selesai")
    label.config(text="Klik tombol di bawah ini jika ingin memulai diagnosa lagi.")

# ================= FUNGSI MULAI ULANG =================
def mulai():
    global i, gejala_user
    i = 0  # reset index
    gejala_user = []  # reset data
    btn_mulai.pack_forget()  # sembunyikan tombol mulai
    btn_ya.pack(side="left", padx=8)  # tampilkan tombol Ya
    btn_tidak.pack(side="left", padx=8)  # tampilkan tombol Tidak
    tampil()  # mulai pertanyaan

# ================= GUI =================
root = tk.Tk()  # buat window utama
root.title("Sistem Pakar Diagnosa Komputer")
root.geometry("470x260")
root.resizable(False, False)
root.configure(bg="#f2f2f2")  # warna background

judul = tk.Label(root,text="Sistem Pakar Diagnosa Kerusakan Komputer",font=("Arial", 13, "bold"),bg="#f2f2f2",fg="black")   # judul
judul.pack(pady=(18, 8))

info = tk.Label(root,text="Tekan tombol untuk memulai diagnosa",font=("Arial", 10),bg="#f2f2f2")    # info progress
info.pack()

label = tk.Label(root,text="Klik 'Mulai Diagnosa' untuk mulai.",font=("Arial", 11),bg="white",width=42,height=5,wraplength=360,relief="groove",bd=1,justify="center")   # kotak pertanyaan
label.pack(pady=15)

frame = tk.Frame(root, bg="#f2f2f2")    # frame tombol
frame.pack()

btn_ya = tk.Button(frame,text="Ya",width=10,bg="#d9d9d9",command=lambda: klik(True))        # tombol YA
btn_tidak = tk.Button(frame,text="Tidak",width=10,bg="#d9d9d9",command=lambda: klik(False)) # tombol TIDAK

btn_mulai = tk.Button(root,text="Mulai Diagnosa",width=18,font=("Arial", 10, "bold"),bg="#d9d9d9",command=mulai)    # tombol mulai
btn_mulai.pack(pady=8)

root.mainloop()# jalankan program