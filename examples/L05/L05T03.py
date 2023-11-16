import sys

def average(x, y, b):   #lasketaan keskiarvo
    yhteenlasku = x + y + b
    keskiarvo = round(yhteenlasku / 3, 1)
    return keskiarvo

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
    while True:
        try:    #Tarkistetaan käyttäjän syöte
            x = int(input("Anna kokonaisluku: "))
            y = int(input("Anna toinen kokonaisluku: "))
            b = int(input("Anna kolmas kokonaisluku: "))
            break
        except ValueError:
            print("Virheellinen syöte! Syötä kokonaisluku.")
    tulos = average(x,y,b)
    print("lukujen keskiarvo on", tulos)
    sulku_kysy()