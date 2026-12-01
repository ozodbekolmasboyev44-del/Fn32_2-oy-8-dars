daftar_narxi = float(input("Bitta daftar narxini kiriting (so'mda):"))
daftar_soni = int(input("Daftar sonini kiriting:"))

ruchka_narxi = float(input("Bitta ruchka narxini kiriting (so'mda):"))
ruchka_soni = int(input("ruchka sonini kiriting:"))

umumiy_daftar_narxi = daftar_narxi * daftar_soni
umumiy_ruchka_narxi = ruchka_narxi * ruchka_soni

print(f"\nDaftar umumiy narxi: {umumiy_daftar_narxi} so'm ")
print(f"\nruchka umumiy narxi: {umumiy_ruchka_narxi} so'm ")