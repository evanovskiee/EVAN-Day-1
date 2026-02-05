# Program Mencetak Piramida Bintang

# 1. Mengambil input jumlah baris dari pengguna
baris = int(input("Masukkan jumlah baris: "))

# 2. Perulangan untuk setiap baris
for i in range(1, baris + 1):
    # Mencetak spasi agar bintang rata tengah
    # Semakin ke bawah, spasi semakin berkurang
    print(" " * (baris - i), end="")
    
    # Mencetak bintang dengan spasi di antaranya
    print("* " * i)