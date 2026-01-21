import math

# =========================
# FUNGSI PERHITUNGAN
# =========================
def persegi(sisi):
    luas = sisi * sisi
    keliling = 4 * sisi
    return luas, keliling

def persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling

def segitiga(alas, tinggi, sisi1, sisi2, sisi3):
    luas = 0.5 * alas * tinggi
    keliling = sisi1 + sisi2 + sisi3
    return luas, keliling

def lingkaran(jari):
    luas = math.pi * jari * jari
    keliling = 2 * math.pi * jari
    return luas, keliling

# =========================
# PROGRAM UTAMA
# =========================
menu = [
    "Persegi",
    "Persegi Panjang",
    "Segitiga",
    "Lingkaran"
]

while True:
    print("\n=== APLIKASI BANGUN DATAR ===")
    for i in range(len(menu)):
        print(f"{i+1}. {menu[i]}")
    print("5. Keluar")

    pilihan = int(input("Pilih menu (1-5): "))

    if pilihan == 1:
        sisi = float(input("Masukkan sisi: "))
        luas, keliling = persegi(sisi)

    elif pilihan == 2:
        p = float(input("Masukkan panjang: "))
        l = float(input("Masukkan lebar: "))
        luas, keliling = persegi_panjang(p, l)

    elif pilihan == 3:
        alas = float(input("Masukkan alas: "))
        tinggi = float(input("Masukkan tinggi: "))
        s1 = float(input("Sisi 1: "))
        s2 = float(input("Sisi 2: "))
        s3 = float(input("Sisi 3: "))
        luas, keliling = segitiga(alas, tinggi, s1, s2, s3)

    elif pilihan == 4:
        r = float(input("Masukkan jari-jari: "))
        luas, keliling = lingkaran(r)

    elif pilihan == 5:
        print("Terima kasih telah menggunakan aplikasi.")
        break

    else:
        print("Pilihan tidak valid!")
        continue

    print(f"Luas     : {luas:.2f}")
    print(f"Keliling : {keliling:.2f}")
