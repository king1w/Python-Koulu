import sys
import random

def lotto():
    lottorivi = []
    while len(lottorivi) < 7:   #Looppi joka pyörii niin kauan kunnes on lotto-listassa 7 numeroa
        numero = random.randint(1, 40)
        if numero not in lottorivi: #jos numero ei ole listassa niin lisätään se
            lottorivi.append(numero)
    lottorivi.sort()    #järjestetään numerot järjestykseen
    lottorivi_merkkijonona = ','.join(map(str, lottorivi))  #lisätään pilkut numeroiden perään
    return lottorivi_merkkijonona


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
    lottorivi=lotto()
    print(lottorivi)
    sulku_kysy()
