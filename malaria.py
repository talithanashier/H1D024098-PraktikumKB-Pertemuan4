# PERCOBAAN 2
# Gejala Penyakit Malaria - Sistem Pakar Sederhana
# Sesuai dengan modul praktikum

# ========== DATABASE PENYAKIT DAN GEJALA ==========
# rules_penyakit: nama penyakit dan daftar gejalanya (sesuai modul halaman 6)
rules_penyakit = {
    "Malaria Tertiana": {"nyeri_otot", "muntah", "kejang"},
    "Malaria Quartana": {"menggigil", "tidak_enak_badan", "nyeri_otot"},
    "Malaria Tropika": {"keringat_dingin", "sakit_kepala", "mimisan", "mual"},
    "Malaria Pernisiosa": {"menggigil", "tidak_enak_badan", "demam", "mimisan", "mual"}
}

# ========== DATABASE GEJALA PASIEN (Dinamis) ==========
# Seperti database dynamic di Prolog
gejala_pasien_db = {}  # format: {nama_pasien: set(gejala)}

# ========== FUNGSI DIAGNOSA ==========
def diagnosa_malaria(gejala_input):
    """
    Mendiagnosis penyakit berdasarkan gejala input
    Returns: list of penyakit yang terdeteksi
    """
    hasil_diagnosa = []
    
    for penyakit, gejala_syarat in rules_penyakit.items():
        # Cek apakah SEMUA gejala syarat terpenuhi oleh input user
        if gejala_syarat.issubset(gejala_input):
            hasil_diagnosa.append(penyakit)
    
    return hasil_diagnosa if hasil_diagnosa else []

# ========== FUNGSI PROLOG-STYLE (assertz, retract) ==========
def assertz_gejala(pasien, gejala):
    """
    Menambah fakta gejala ke pasien (seperti assertz di Prolog)
    """
    if pasien not in gejala_pasien_db:
        gejala_pasien_db[pasien] = set()
    gejala_pasien_db[pasien].add(gejala)
    print("true")

def retract_gejala(pasien, gejala):
    """
    Menghapus fakta gejala dari pasien (seperti retract di Prolog)
    """
    if pasien in gejala_pasien_db and gejala in gejala_pasien_db[pasien]:
        gejala_pasien_db[pasien].remove(gejala)
        print("true")
    else:
        print("false")

def penyakit(pasien):
    """
    Query penyakit untuk pasien tertentu (seperti penyakit/2 di Prolog)
    Returns: list of penyakit yang terdeteksi
    """
    if pasien not in gejala_pasien_db or not gejala_pasien_db[pasien]:
        return []
    
    return diagnosa_malaria(gejala_pasien_db[pasien])

# ========== SIMULASI PERCOBAAN (Sesuai Modul Halaman 7) ==========
def simulasi_percobaan():
    """
    Melakukan simulasi sesuai langkah-langkah di modul
    """
    print("=" * 60)
    print("PERCOBAAN 2 - GEJALA PENYAKIT MALARIA")
    print("=" * 60)
    
    # Langkah 1: Query penyakit(steph, Penyakit) - belum ada data
    print("\n1. ?- penyakit(steph, Penyakit).")
    hasil = penyakit("steph")
    if hasil:
        for h in hasil:
            print(f"   Penyakit = {h}")
    else:
        print("   false (belum ada data gejala)")
    
    # Langkah 2: assertz(gejala(steph, nyeri_otot))
    print("\n2. ?- assertz(gejala(steph, nyeri_otot)).")
    assertz_gejala("steph", "nyeri_otot")
    
    # Langkah 3: assertz(gejala(steph, menggigil))
    print("\n3. ?- assertz(gejala(steph, menggigil)).")
    assertz_gejala("steph", "menggigil")
    
    # Langkah 4: assertz(gejala(steph, tidak_enak_badan))
    print("\n4. ?- assertz(gejala(steph, tidak_enak_badan)).")
    assertz_gejala("steph", "tidak_enak_badan")
    
    # Langkah 5: Query penyakit(steph, Penyakit) - harusnya Malaria Quartana
    print("\n5. ?- penyakit(steph, Penyakit).")
    hasil = penyakit("steph")
    for h in hasil:
        print(f"   Penyakit = {h}")
    
    # Langkah 6: retract(gejala(steph, nyeri_otot))
    print("\n6. ?- retract(gejala(steph, nyeri_otot)).")
    retract_gejala("steph", "nyeri_otot")
    
    # Langkah 7: assertz(gejala(steph, demam))
    print("\n7. ?- assertz(gejala(steph, demam)).")
    assertz_gejala("steph", "demam")
    
    # Langkah 8: assertz(gejala(steph, mimisan))
    print("\n8. ?- assertz(gejala(steph, mimisan)).")
    assertz_gejala("steph", "mimisan")
    
    # Langkah 9: assertz(gejala(steph, mual))
    print("\n9. ?- assertz(gejala(steph, mual)).")
    assertz_gejala("steph", "mual")
    
    # Langkah 10: Query penyakit(steph, Penyakit)
    print("\n10. ?- penyakit(steph, Penyakit).")
    hasil = penyakit("steph")
    for h in hasil:
        print(f"    Penyakit = {h}")
    
    print("\n" + "=" * 60)
    print("Catatan: Di SWI-Prolog, tekan SPASI untuk lanjut ke jawaban")
    print("selanjutnya hingga semua jawaban ditampilkan.")
    print("=" * 60)

# ========== FUNGSI INTERAKTIF (Tambahan) ==========
def diagnosa_interaktif():
    """
    Mode interaktif: user memasukkan gejala, program mendiagnosis
    """
    print("\n" + "=" * 60)
    print("MODE DIAGNOSA INTERAKTIF")
    print("=" * 60)
    print("\nMasukkan gejala yang dialami (pisahkan dengan koma)")
    print("Gejala yang tersedia:")
    semua_gejala = set()
    for gejala_set in rules_penyakit.values():
        semua_gejala.update(gejala_set)
    for g in sorted(semua_gejala):
        print(f"  - {g}")
    
    input_gejala = input("\nGejala: ").lower().strip()
    gejala_user = set([g.strip() for g in input_gejala.split(",")])
    
    print(f"\nGejala yang dimasukkan: {gejala_user}")
    hasil = diagnosa_malaria(gejala_user)
    
    if hasil:
        print(f"\nHasil Diagnosa: {', '.join(hasil)}")
    else:
        print("\nHasil Diagnosa: Tidak terdeteksi penyakit malaria")

# ========== MAIN PROGRAM ==========
if __name__ == "__main__":
    # Jalankan simulasi sesuai modul
    simulasi_percobaan()
    
    # Tanya apakah ingin mode interaktif
    print("\n\nApakah Anda ingin mencoba diagnosa interaktif? (y/t): ", end="")
    if input().lower() == 'y':
        diagnosa_interaktif()