# Program Menghitung Keliling dan Luas Bangun Datar

print("=== 1. Persegi ===")
sisi = float(input("Masukkan panjang sisi: "))
luas_p = sisi * sisi
keliling_p = 4 * sisi
print(f"Luas: {luas_p} | Keliling: {keliling_p}\n")

print("=== 2. Persegi Panjang ===")
p = float(input("Masukkan panjang: "))
l = float(input("Masukkan lebar: "))
luas_pp = p * l
keliling_pp = 2 * (p + l)
print(f"Luas: {luas_pp} | Keliling: {keliling_pp}\n")

print("=== 3. Trapesium Sama Kaki ===")
a = float(input("Masukkan sisi sejajar atas (a): "))
b = float(input("Masukkan sisi sejajar bawah (b): "))
t = float(input("Masukkan tinggi (t): "))
m = float(input("Masukkan panjang sisi miring: ")) # Untuk keliling

luas_tr = 0.5 * (a + b) * t
keliling_tr = a + b + (2 * m)
print(f"Luas: {luas_tr} | Keliling: {keliling_tr}")