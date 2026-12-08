# Nama : AGSYAM DWI SAPUTRA
# NIM  : 2261571
# Soal 4 - Antrean Konsultasi Mahasiswa

antrean = ["Budi", "Andi", "Siti", "Rina"]

nama_baru = "Doni"
nama_prioritas = "Rizky"

antrean.append(nama_baru)
antrean.insert(0, nama_prioritas)

dilayani = antrean.pop(0)

print("\n===== ANTREAN KONSULTASI =====")
print("Nama yang dilayani :", dilayani)
print("Sisa antrean       :", antrean)
print("Jumlah tersisa     :", len(antrean))
print("Dua nama terdepan  :", antrean[:2])