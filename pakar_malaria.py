# PERCOBAAN 3
# Sistem Pakar Malaria - Berbasis Console (Interaktif)
# Output SESUAI MODUL

import os

# ========== DATABASE DINAMIS (seperti dynamic di Prolog) ==========
gejala_pos = set()  # gejala yang dijawab YA
gejala_neg = set()  # gejala yang dijawab TIDAK

# ========== DAFTAR PERTANYAAN (sesuai modul halaman 8-9) ==========
def pertanyaan(gejala):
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
    return pertanyaan_dict.get(gejala, f"Apakah Anda mengalami {gejala}?")

# ========== FUNGSI DIAGNOSA GEJALA (sesuai modul halaman 9) ==========
def diagnosa(gejala_name):
    """Menanyakan gejala ke user dan menyimpan status"""
    print(pertanyaan(gejala_name))
    jawaban = input(" (y/t): ").lower()
    
    if jawaban == 'y':
        gejala_pos.add(gejala_name)
        return True
    else:
        gejala_neg.add(gejala_name)
        return False

def gejala(gejala_name):
    """Memeriksa status gejala dari database, atau menanyakan ke user"""
    if gejala_name in gejala_pos:
        return True
    elif gejala_name in gejala_neg:
        return False
    else:
        return diagnosa(gejala_name)

# ========== ATURAN PENYAKIT (sesuai modul halaman 9-10) ==========
def terdeteksi(penyakit):
    """Mencetak hasil diagnosis"""
    print(f"Anda terdeteksi penyakit {penyakit}")

def penyakit_tertiana():
    if (gejala("nyeri_otot") and 
        gejala("muntah") and 
        gejala("kejang")):
        terdeteksi("Malaria Tertiana")
        return True
    return False

def penyakit_quartana():
    if (gejala("nyeri_otot") and 
        gejala("menggigil") and 
        gejala("tidak_enak_badan")):
        terdeteksi("Malaria Quartana")
        return True
    return False

def penyakit_tropika():
    if (gejala("keringat_dingin") and 
        gejala("sakit_kepala") and 
        gejala("mimisan") and 
        gejala("mual")):
        terdeteksi("Malaria Tropika")
        return True
    return False

def penyakit_pernisiosa():
    if (gejala("menggigil") and 
        gejala("tidak_enak_badan") and 
        gejala("demam") and 
        gejala("mimisan") and 
        gejala("mual")):
        terdeteksi("Malaria Pernisiosa")
        return True
    return False

# ========== FUNGSI CLEAR DATABASE ==========
def clear_db():
    """Membersihkan database gejala (seperti retractall di Prolog)"""
    global gejala_pos, gejala_neg
    gejala_pos.clear()
    gejala_neg.clear()

# ========== MAIN PROGRAM (sesuai modul halaman 10) ==========
def clear_screen():
    """Membersihkan layar console"""
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    while True:
        clear_screen()
        print("=" * 50)
        print("DIAGNOSA PENYAKIT MALARIA")
        print("=" * 50)
        print()
        
        # Jalankan semua diagnosa penyakit
        ada_penyakit = False
        if penyakit_tertiana():
            ada_penyakit = True
        if penyakit_quartana():
            ada_penyakit = True
        if penyakit_tropika():
            ada_penyakit = True
        if penyakit_pernisiosa():
            ada_penyakit = True
        
        if not ada_penyakit:
            print("Tidak terdeteksi penyakit malaria.")
        
        # Tanya apakah ingin mengulang
        print()
        print("-" * 50)
        print("INGIN MENGULANG? (y/t): ", end="")
        jawaban = input().lower()
        
        if jawaban != 'y':
            print()
            print("Terima kasih telah menggunakan sistem pakar malaria.")
            break
        
        clear_db()

if __name__ == "__main__":
    main()