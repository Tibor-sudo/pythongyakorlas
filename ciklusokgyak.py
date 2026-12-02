import  random

print("Véletlenszám:")
szam = random.randint(10, 15)
while szam != 13:
    szam = random.randint(10, 15)
    print(szam)
if szam == 13:
    print("\nciklus vége")

print("szamok 0..10")
i = 0
while i < 10:
    print(i)
    i += 1
print("\nCiklus vége")

print("szamok1..7")
i = 1
while i < 7:
    print(i)
    i += 1
print("\nCiklus vége")

#Abszolút érték

i = 3
while i >= -3:
    abszErtek = abs(i)
    print(f" |{i:>3}| = {abszErtek}" )
    i -= 1
print("\nciklus vége")
