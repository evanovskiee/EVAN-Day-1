import math

print("=== 1. Volume Tabung ===")
r = float(input("Masukkan jari-jari alas (r): "))
t_tabung = float(input("Masukkan tinggi tabung (t): "))

# Rumus: pi * r^2 * t
volume_tabung = math.pi * (r**2) * t_tabung

print(f"Volume Tabung: {volume_tabung:.2f}\n")

print("=== 2. Volume Balok ===")
p = float(input("Masukkan panjang (p): "))
l = float(input("Masukkan lebar (l): "))
t_balok = float(input("Masukkan tinggi (t): "))

# Rumus: p * l * t
volume_balok = p * l * t_balok

print(f"Volume Balok: {volume_balok:.2f}")