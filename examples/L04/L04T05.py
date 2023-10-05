import sys
import random

def lotto():
    lottorivi = []
    while len(lottorivi) < 7:
        numero = random.randint(1, 40)
        if numero not in lottorivi:
            lottorivi.append(numero)
    
    lottorivi.sort()
    lottorivi_merkkijonona = ','.join(map(str, lottorivi))
    return lottorivi_merkkijonona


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
    lottorivi=lotto()
    print(lottorivi)
    sulku_kysy()
