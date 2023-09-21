import sys
import math

def neliojuuri():
    while True:
        try:
            luku = int(input("Syötä luku 1-10: "))
            määrä = 1
            while määrä <= luku:
                print("luvun", määrä, "neliö on ", määrä*määrä)
                määrä += 1
            break
        except ValueError:
            print("Virheellinen syöte! Syötä kokonaisluku.")
        print("luvun ",luku, "neliö on: ")
        return luku


def sulku_kysy():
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