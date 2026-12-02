import random

adatok = []
i = 0
while i < 7:
    ertek = random.randint( -25, 15)
    adatok.append(ertek)
    i += 1
print()

def listaMegjelenitese():
    #adatok = [3, -5, 21, 125, 0, -9]
    i = 0
    while i < len(adatok):
        print(adatok[i], end=" ")
        i += 1
    print()

    i = 0
    while i < len(adatok):
        ertek = adatok[i]
        print(f"[{i}] = {adatok[i]:>3}")
        i += 1

listaMegjelenitese()

#számolás
ossz = 42
print(f"össz érték:{ossz}")
#számolás v2
print("össz érték: ", end="")
ossz = 42
print(ossz)


print("össz érték: ", end="")
i = 0
valtozo = 0
while i < len(adatok):
    valtozo += adatok[i]
    i += 1
print(valtozo)


i = 0
valtozo = 0
while i < len(adatok):
    valtozo += adatok[i]
    i += 1
    atlag = valtozo/ len(adatok)
print(f"átlag: {atlag:.3f}")

i = 0
valtozo = 0
while i < len(adatok):
    valtozo += adatok[i]
    i += 1
    atlag = valtozo/ len(adatok)
print(atlag)

i = 0
kissebbDarab = 0
nagyobbDarab = 0
while i < len(adatok):
    if adatok[i] < atlag:
        kissebbDarab += 1
    else:
        nagyobbDarab += 1
    i += 1
print(f"Átlag alatti számok: {kissebbDarab}")
print(f"Átlag feletti számok: {nagyobbDarab}")


print("Legnagyobb elem: ", end="")
max = 0
i = 1
while i < len(adatok):
    aktualisErtek = adatok[i]
    if aktualisErtek > adatok[max]:
        max = i
    i+= 1
print(f"értéke: {adatok[max]}, helye {max}. index")

