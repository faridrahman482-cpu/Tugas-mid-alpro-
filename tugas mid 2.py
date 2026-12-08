# NAMA : MARIKA YANA
# NIM  : 22615046
# KELAS: B
# SOAL 2 - NOTA PEMBELIAN PAKET

data = [
    ("Paket Kabel", 25000, 5),
    ("Paket Kabel", 25000, 6),
    ("Paket Sensor", 37500.50, 4)
]

print("==============================================")
print("          NOTA PEMBELIAN PAKET")
print("==============================================")

for nama, harga, jumlah in data:
    subtotal = harga * jumlah

    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0

    bayar = subtotal - diskon

    print(f"Nama Paket : {nama:<15}")
    print(f"Jumlah     : {jumlah:>10}")
    print(f"Harga      : Rp{harga:>12,.2f}")
    print(f"Subtotal   : Rp{subtotal:>12,.2f}")
    print(f"Diskon     : Rp{diskon:>12,.2f}")
    print(f"Bayar      : Rp{bayar:>12,.2f}")
    print("----------------------------------------------")