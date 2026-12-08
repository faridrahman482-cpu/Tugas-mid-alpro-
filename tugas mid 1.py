# NAMA : MARIKA YANA
# NIM  : 22615046
# KELAS: B
# SOAL 1 - KARTU PESERTA PRAKTIKUM

data = [
    (" ayu putri ", "024005", " sti-a "),
    (" bUDI santoso ", "024012", " sti-b ")
]

print("==========================================")
print("       KARTU PESERTA PRAKTIKUM")
print("==========================================")

for nama, nim, kelas in data:

    nama = nama.strip().title()
    kelas = kelas.strip().upper()
    kode = kelas + "-" + nim[-3:]

    print("Nama  :", nama)
    print("NIM   :", nim)
    print("Kelas :", kelas)
    print("Kode  :", kode)
    print("------------------------------------------")