
# Nama : AGSYAM DWI SAPUTRA
# NIM  : 2261571
# Soal 5 - Arsip Peserta Praktikum

peserta_awal = []

print("Masukkan 3 nama peserta awal:")

peserta_awal.append(input("Nama 1: "))
peserta_awal.append(input("Nama 2: "))
peserta_awal.append(input("Nama 3: "))

peserta_baru = input("Masukkan peserta baru: ")

# Menulis data awal
with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(peserta_awal) + "\n")

# Menambahkan peserta baru
with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Membaca isi file
with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
    isi = file.read()

print("\n===== ARSIP PESERTA PRAKTIKUM =====")
print(isi, end="")
