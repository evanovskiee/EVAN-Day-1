# Program Menentukan Ganjil atau Genap

print("=== Cek Angka Ganjil/Genap ===")
angka = int(input("Masukkan sebuah angka bulat: "))

# Logika Modulo:
# Jika angka dibagi 2 sisanya adalah 0, maka Genap.
# Jika tidak, maka Ganjil.

if angka % 2 == 0:
    print(f"Angka {angka} adalah GENAP.")
else:
    print(f"Angka {angka} adalah GANJIL.")

print("-" * 30)

# Tambahan: Mencetak deret ganjil & genap dalam rentang tertentu
print("=== Cetak Deret dalam Rentang 1-10 ===")
genap = [str(x) for x in range(1, 11) if x % 2 == 0]
ganjil = [str(x) for x in range(1, 11) if x % 2 != 0]

print("Angka Genap :", ", ".join(genap))
print("Angka Ganjil:", ", ".join(ganjil))