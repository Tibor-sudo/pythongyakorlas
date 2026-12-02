versenyzok = []
print(f"versenyzők száma:  {len(versenyzok)}")
""" IndexError: list index out of range """



versenyzok.append("Péter")
print(f"versenyzők száma:  {len(versenyzok)}")
print(f"első versenyző: {versenyzok[0]}")

""""Bekérem"""""
#versenyzo = input("1. versenyző neve:")
#versenyzok.append(versenyzo)
#versenyzo = input("2. versenyző neve:")
#versenyzok.append(versenyzo)
i = 0
while i < 4:
    versenyzo = input(f"{i+1} versenyző neve:")
    versenyzok.append(versenyzo)
    i += 1

i = 0
while i < len(versenyzok):
    print(versenyzok[i])
    i += 1
print()
print(f"Bírü: {versenyzok[0]}")
i = 0
while i < len(versenyzok):
    print(f"{i}. versenyző:")
    i += 1
print()

jatekosPontjai = [5, 7, 9, 11]
#jatekos = versenyzok[1]
#pont = jatekosokPontjai[0]
i = 0
while i < len(jatekosPontjai):
    jatekos = versenyzok[i+1]
    pont = jatekosPontjai[i]
    print(f"{jatekos} pontja: {pont}")
    i += 1
print()

#két fajta megoldás :-)
mindenkiPontjai = [-1, 5, 7, 9,11]
jatekos = versenyzok[1]
pont = jatekosPontjai[1]