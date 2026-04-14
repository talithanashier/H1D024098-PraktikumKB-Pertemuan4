Talitha Maharani Nashier
H1D024098
Shift C

# Sistem Pakar Diagnosa Kerusakan Komputer

## Deskripsi
Program ini merupakan aplikasi berbasis GUI yang dibuat menggunakan Python dan library Tkinter. Sistem ini digunakan untuk membantu pengguna dalam mengidentifikasi kemungkinan kerusakan pada komputer atau laptop berdasarkan gejala yang dialami.

Pengguna akan menjawab beberapa pertanyaan dengan pilihan "Ya" atau "Tidak", kemudian sistem akan memproses jawaban tersebut untuk menampilkan hasil diagnosa beserta solusi.


## Fitur Utama
- Diagnosa kerusakan komputer berbasis gejala
- Tampilan GUI sederhana dan interaktif
- Input menggunakan tombol "Ya" dan "Tidak"
- Menampilkan hasil diagnosa dan solusi
- Dapat mengulang proses diagnosa

## Struktur Program
Program terdiri dari beberapa bagian utama:
- **Data Gejala** → daftar pertanyaan yang diberikan ke pengguna
- **Knowledge Base** → data kerusakan, gejala, dan solusi
- **Fungsi Diagnosa** → proses pencocokan gejala
- **Antarmuka GUI** → tampilan interaksi pengguna

## Mekanisme Kerja
Sistem bekerja dengan metode rule-based menggunakan pendekatan forward chaining:
1. Pengguna menjawab pertanyaan gejala
2. Sistem menyimpan jawaban "Ya"
3. Sistem mencocokkan dengan knowledge base
4. Sistem menghitung kecocokan
5. Sistem menampilkan hasil diagnosa

## Cara Menjalankan Program
1. Pastikan Python sudah terinstall
2. Jalankan file:
   ```bash
   pakar_diagnosa_gui.py
