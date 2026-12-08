# NAMA : MARIKA YANA
# NIM  : 22615046
# KELAS: B
# SOAL 5 - ARSIP PESERTA PRAKTIKUM

def arsip(peserta_awal, peserta_baru, uji):

    teks = "\n".join(peserta_awal) + "\n"

    with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
        file.write(teks)

    with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
        file.write(peserta_baru + "\n")

    with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
        isi = file.read()

    print("\nDATA UJI", uji)
    print("============================")
    print(isi)
    print("============================")


peserta_A = ["Ayu", "Budi", "Citra"]
peserta_baru_A = "Dinda"

peserta_B = ["Eko", "Fani", "Gilang"]
peserta_baru_B = "Hana"

arsip(peserta_A, peserta_baru_A, "A")
arsip(peserta_B, peserta_baru_B, "B")