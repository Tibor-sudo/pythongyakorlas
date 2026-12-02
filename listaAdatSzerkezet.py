#Nem lehet ciklusba foglalni
nev0 = "Pali"
nev1 = "Ede"
nev2 = "Ida"
nev3 = "Anna"

nevek = ["Pál","Ede","Ida", "Anna"]
#print(nevek[1])
i = 0
while i < len(nevek):
    print(f"{nevek[i]}(hossz:{len(nevek[i])})")
    i += 1
print("\nciklus vége")

print(f"első név: {nevek[0]}")
nevekSzama = len(nevek)
print(f"utolsó név: {nevek[nevekSzama-1]}")