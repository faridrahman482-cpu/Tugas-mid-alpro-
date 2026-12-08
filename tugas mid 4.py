# NAMA : MARIKA YANA
# NIM  : 22615046
# KELAS: B
# SOAL 4 - ANTREAN KONSULTASI

print("====== DATA UJI A ======")

antrean = ["Andi", "Budi", "Citra"]
nama_baru = "Dinda"
nama_prioritas = "Eko"

antrean.append(nama_baru)
antrean.insert(0, nama_prioritas)
dilayani = antrean.pop(0)

print("Dilayani       :", dilayani)
print("Sisa antrean   :", antrean)
print("Jumlah tersisa :", len(antrean))
print("Dua terdepan   :", antrean[:2])


print("\n====== DATA UJI B ======")

antrean = ["Fani", "Gilang", "Hana"]
nama_baru = "Indra"
nama_prioritas = "Joko"

antrean.append(nama_baru)
antrean.insert(0, nama_prioritas)
dilayani = antrean.pop(0)

print("Dilayani       :", dilayani)
print("Sisa antrean   :", antrean)
print("Jumlah tersisa :", len(antrean))
print("Dua terdepan   :", antrean[:2])