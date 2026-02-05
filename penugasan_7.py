# Program Menghitung Gaji Bersih Karyawan

print("=== Program Hitung Gaji ===")

# 1. Input: Nama dan Gaji Pokok
nama = input("Masukkan Nama: ")
gaji_pokok = float(input("Masukkan Gaji Pokok: "))

# 2. Proses: Perhitungan sesuai Flowchart
# Tunjangan = 20% x Gaji Pokok
tunjangan = 0.20 * gaji_pokok

# Pajak = 15% x (Gaji Pokok + Tunjangan)
pajak = 0.15 * (gaji_pokok + tunjangan)

# Gaji Bersih = Gaji Pokok + Tunjangan - Pajak
gaji_bersih = gaji_pokok + tunjangan - pajak

# 3. Output: Nama, Gaji Pokok, dan Gaji Bersih
print("-" * 30)
print(f"Nama         : {nama}")
print(f"Gaji Pokok   : Rp{gaji_pokok:,.2f}")
print(f"Gaji Bersih  : Rp{gaji_bersih:,.2f}")
print("-" * 30)