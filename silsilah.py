# PERCOBAAN 1
# Silsilah Keluarga - Output SESUAI MODUL

# ========== FAKTA ==========
data_parent = [
    ("alya", "bima"),
    ("alya", "satria"),
    ("bima", "david"),
    ("bima", "emma"),
    ("satria", "yunita"),
    ("satria", "grace")
]

# ========== FUNGSI QUERY ==========

# Query 1: parent(bima, Anak)
def query_parent(orang_tua):
    hasil = [anak for pt, anak in data_parent if pt == orang_tua]
    return hasil

# Query 2: grandparent(alya, Cucu)
def query_grandparent(kakek_nenek):
    hasil = []
    # Cari anak dari kakek/nenek
    anak_kandung = [anak for pt, anak in data_parent if pt == kakek_nenek]
    # Cari cucu (anak dari anak)
    for anak in anak_kandung:
        cucu = [c for pt, c in data_parent if pt == anak]
        hasil.extend(cucu)
    return hasil

# Query 3: sibling(bima, satria)
def query_sibling(x, y):
    # Cari orang tua dari x
    orang_tua_x = [pt for pt, anak in data_parent if anak == x]
    # Cari orang tua dari y
    orang_tua_y = [pt for pt, anak in data_parent if anak == y]
    # Jika ada orang tua yang sama dan x != y
    if set(orang_tua_x) & set(orang_tua_y) and x != y:
        return True
    return False

# Query 4: ancestor(Leluhur, emma)
def query_ancestor(keturunan):
    hasil = []
    # Cari orang tua langsung
    orang_tua = [pt for pt, anak in data_parent if anak == keturunan]
    hasil.extend(orang_tua)
    # Cari orang tua dari orang tua (rekursif)
    for ot in orang_tua:
        hasil.extend(query_ancestor(ot))
    return list(set(hasil))  # hilangkan duplikat


# ========== EKSEKUSI QUERY (Output persis seperti modul) ==========

print("=" * 60)
print("PERCOBAAN 1 - SILSILAH KELUARGA")
print("=" * 60)

# Query 1
print("\n1. ?- parent(bima, Anak).")
anak_bima = query_parent("bima")
for anak in anak_bima:
    print(f"   Anak = {anak}")

# Query 2
print("\n2. ?- grandparent(alya, Cucu).")
cucu_alya = query_grandparent("alya")
for cucu in cucu_alya:
    print(f"   Cucu = {cucu}")

# Query 3
print("\n3. ?- sibling(bima, satria).")
if query_sibling("bima", "satria"):
    print("   true")
else:
    print("   false")

# Query 4
print("\n4. ?- ancestor(Leluhur, emma).")
leluhur_emma = query_ancestor("emma")
for leluhur in leluhur_emma:
    print(f"   Leluhur = {leluhur}")