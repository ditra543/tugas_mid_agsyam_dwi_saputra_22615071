# Nama  : AGSYAM DWI SAPUTRA
# NIM   : 2261571
# Soal 2 - Nota Pembelian Paket Praktikum

produk = ("Paket Kabel", 25000)
jumlah = 6

nama, harga = produk
subtotal = harga * jumlah

if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

bayar = subtotal - diskon

print("\n========== NOTA PEMBELIAN ==========")
print(f"{'Nama Paket':<15}: {nama}")
print(f"{'Jumlah':<15}: {jumlah:>10}")
print(f"{'Harga':<15}: Rp{harga:>12.2f}")
print(f"{'Subtotal':<15}: Rp{subtotal:>12.2f}")
print(f"{'Diskon':<15}: Rp{diskon:>12.2f}")
print(f"{'Bayar':<15}: Rp{bayar:>12.2f}")