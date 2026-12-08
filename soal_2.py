# NIM  : 22615099
# Nama : Fitra Rama Aditya
# Soal 2 - Nota Pembelian Paket Praktikum

def cetak_nota(produk, jumlah):
    nama, harga = produk
    subtotal = harga * jumlah
    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0
    bayar = subtotal - diskon

    print(f"{'Paket':<10}: {nama}")
    print(f"{'Jumlah':<10}: {jumlah:>15d}")
    print(f"{'Harga':<10}: Rp{harga:>15,.2f}")
    print(f"{'Subtotal':<10}: Rp{subtotal:>15,.2f}")
    print(f"{'Diskon':<10}: Rp{diskon:>15,.2f}")
    print(f"{'Bayar':<10}: Rp{bayar:>15,.2f}")

print("=== Uji A ===")
cetak_nota(("Paket Kabel", 25000), 5)
print()
print("=== Uji B ===")
cetak_nota(("Paket Kabel", 25000), 6)
print()
print("=== Uji C ===")
cetak_nota(("Paket Sensor", 37500.50), 4)