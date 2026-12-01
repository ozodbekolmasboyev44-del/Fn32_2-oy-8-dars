kompyuter_nomi = input("Kompyuter nomi: ")
ram = int(input("RAM hajmini kiriting (GB): "))
ssd = int(input("SSD hajmini kiriting (GB): "))
ghz = float(input("Protsessor chastotasini kiriting (GHz): "))

print(f"\nKompyuter nomi: {kompyuter_nomi} | Turi: {type(kompyuter_nomi)}")
print(f"RAM hajmi: {ram} GB | Turi: {type(ram)}")
print(f"SSD hajmi: {ssd} GB | Turi: {type(ssd)}")
print(f"Protsessor chastotasi: {ghz} GHz | Turi: {type(ghz)}")