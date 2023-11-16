import sys
import math

def neliojuuri():
    while True:
        try:    #kysytään käyttäjältä luku ja tarkistetaan syöte
            luku = int(input("Syötä luku 1-10: "))
            määrä = 1
            while määrä <= luku:
                print("luvun", määrä, "neliö on ", määrä*määrä)
                määrä += 1
            break
        except ValueError:
            print("Virheellinen syöte! Syötä kokonaisluku.")
        print("luvun ",luku, "neliö on: ")


def sulku_kysy():   #kysytään haluaako käyttäjä sulkea ohjelman
    while True:
        global Poistu
        Poistu = input("Haluatko poistua? Kyllä/En ")
        if Poistu == "Kyllä" or Poistu == "kyllä":
            sys.exit()
        elif Poistu == "en" or Poistu == "En":
            break
        else:
            print("En ymmärrä vastaustasi")
while True:
    neliojuuri()
    sulku_kysy()
