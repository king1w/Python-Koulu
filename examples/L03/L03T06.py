import sys

def karkausvuosi():
    try:    #tarkistetaan käyttäjän syöte
        vuosi = int(input("Syötä vuosi: "))
        if (vuosi % 4 == 0 and vuosi % 100 != 0) or (vuosi % 400 == 0): #laskukaava jossa tarkastetaan onko vuosi karkausvuosi
            print(vuosi, "on karkausvuosi.")
        else:
            print(vuosi, "ei ole karkausvuosi.")
    except ValueError:
        print("Virheellinen syöte! Syötä kokonaisluku.")
        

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
    karkausvuosi()
    sulku_kysy()