#2. alkalom
#import curses.ascii
#from curses.ascii import isdigit

'''szam = int(input("Kérek egy számot: "))
    if szam.isdigit:
    szam = int(szam)
    if szam > 0:
        print("Ez a szám pozitív.")
    elif szam < 0:
        print("Ez a szám negatív.")
    else:
        print("Ez a szám nulla. Se nem pozitív, se nem negatív.")
else:
    print("Nem számot adtál meg!")


jegy = int(input("Kérek egy érdemjegyet: "))
while jegy == 1 or jegy > 5 or jegy < 1:
    jegy = int(input("Kérek egy érdemjegyet: "))
    if jegy == 10:
        print("Csillagos ötös!")
        break
else:
    print("Jól teljesített!")
print("Gratulálunk!")

#import random

kocka = random.randint(1,6)
while True:
    tipp = int(input("Dobtam egy kockával. Kérek egy tippet: "))
    if tipp == kocka:
        break
    else:
        print("Próbáld újra.")
print(f"Sikerült kitalálnod. A szám a(z) {kocka} volt.")

uzenet = "Jó reggelt!"
for betu in uzenet:
    print(betu)
    if betu == " ":
        break


lista = (1, 4, 7, 70)
for elem in lista:
    print(elem)

for elem in range(1,4):
    print("Nem lesz többet rossz!")


def fv():
    pass

for elem in range(1,6):
    if elem == 3:
        continue
    print(elem, "Nem leszek többet rossz!")

try:
    print(10/0)
except ZeroDivisionError:
    print("Hiba! Nullával osztás!")
except NameError:
    print("Hiba! Névhiba!")

print("Ok")
'''

while True:
    try:
        szam = int(input("Adj meg egy számot: "))

    except:
        print("Nem számot adott meg!")
    else:
        print("Köszi")
        break