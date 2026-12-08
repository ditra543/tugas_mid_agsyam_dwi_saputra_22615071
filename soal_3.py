
# Nama : AGSYAM DWI SAPUTRA
# NIM  : 2261571
# Soal 3 - Rekap Nilai Praktikum

pilihan = input("Pilih data uji (A/B): ").upper()

if pilihan == "A":
    data = [
        ("Ayu", 80, 90),
        ("Budi", 75, 85),
        ("Citra", 90, 88)
    ]
else:
    data = [
        ("Dinda", 100, 90),
        ("Eko", 60, 70),
        ("Fani", 85, 75)
    ]

total = 0

print("\n========== REKAP NILAI ==========")
print(f"{'Nama':<10} {'Tugas':>8} {'Kuis':>8} {'Akhir':>10}")
print("-" * 40)

for nama, tugas, kuis in data:
    if not (0 <= tugas <= 100 and 0 <= kuis <= 100):
        raise ValueError("Nilai harus antara 0 sampai 100.")

    akhir = (0.60 * tugas) + (0.40 * kuis)
    total += akhir

    print(f"{nama:<10} {tugas:>8} {kuis:>8} {akhir:>10.2f}")

rata = total / len(data)

print("-" * 40)
print(f"Rata-rata nilai akhir: {rata:.2f}")
