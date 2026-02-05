# Program Berdasarkan Flowchart Kelulusan Siswa

while True:
    # 1. Input nilai_siswa
    nilai_siswa = float(input("input nilai_siswa: "))

    # 2. Cek apakah nilai_siswa >= 75
    if nilai_siswa >= 75:
        # Jika Ya -> Cetak Tuntas dan program berakhir (End)
        print("Tuntas")
        break 
    else:
        # Jika Tidak -> Input mengulang
        mengulang = input("input mengulang (Ya/Tidak): ")
        
        # 3. Cek apakah mengulang = "Ya"
        if mengulang.lower() == "ya":
            # Jika Ya -> Kembali ke input nilai_siswa
            continue
        else:
            # Jika Tidak -> Cetak Tidak Tuntas dan program berakhir (End)
            print("Tidak Tuntas")
            break