# NAMA : MARIKA YANA
# NIM  : 22615046
# KELAS: B
# SOAL 3 - REKAP NILAI PRAKTIKUM

def rekap(data, uji):
    total = 0

    print("\n REKAP NILAI PRAKTIKUM DATA UJI", uji)
    print("=" * 50)
    print(f"{'Nama':<10} {'Tugas':>8} {'Kuis':>8} {'Akhir':>8}")

    for nama, tugas, kuis in data:
        akhir = 0.60 * tugas + 0.40 * kuis
        total = total + akhir

        print(f"{nama:<10} {tugas:>8} {kuis:>8} {akhir:>8.2f}")

    rata = total / len(data)
    print("-" * 50)
    print(f"Rata-rata kelas: {rata:.2f}")


data_A = [
    ("Ayu", 80, 90),
    ("Budi", 75, 85),
    ("Citra", 90, 88)
]

data_B = [
    ("Dinda", 100, 90),
    ("Eko", 60, 70),
    ("Fani", 85, 75)
]

rekap(data_A, "A")
rekap(data_B, "B")