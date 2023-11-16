import sys

def sade_laskuri():
    viikkosade = 0
    for i in range(7):
        while True: #loopin avulla tarkistetaan käyttäjän syöte jolloin virheelliset syötteet ei mene for silmukan laskukertoihin
            try:
                sademaara = int(input("Syötä päivän sademäärä kokonaislukuna: "))
                if sademaara > 0:
                    viikkosade += sademaara
                    break
            except ValueError:
                print("Virheellinen syöte! Syötä Kokonaisluku.")
    print("Viikon sademäärä on:", viikkosade)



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
    sade_laskuri()
    sulku_kysy()