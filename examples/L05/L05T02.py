import sys

def subtract(x, y):
    return x - y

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
        try:    #Tarkistetaan käyttäjän antamat luvut
            x = int(input("Anna kokonaisluku: "))
            y = int(input("Anna toinen kokonaisluku: "))
            break
        except ValueError:
            print("Virheellinen syöte! Syötä kokonaisluku.")
    tulos = subtract(x,y)
    print("lukujen erotus on", tulos)
    sulku_kysy()
    