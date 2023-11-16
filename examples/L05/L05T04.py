import sys

def calc_consumption(kulutus, hinta, matka):    #ohjelma joka laskee kulutuksen ja hinnan
    kulunut = round((kulutus / 100) * matka, 2)
    koko_hinta = round(kulunut * hinta, 2)
    return kulunut, koko_hinta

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
            kulutus = float(input("Syötä auton kulutus 100km kohden: "))
            hinta = float(input("Anna polttoaineen hinta(euroa per litra): "))
            matka = float(input("Anna kuljettu matka: "))
            break
        except ValueError:
            print("Virheellinen syöte! Syötä luku(erottimena desimaaleille käytetään pistettä).")
    kulunut, koko_hinta = calc_consumption(kulutus, hinta, matka)
    print("Polttoainetta kului: ",kulunut, " litraa")
    print("Matkan kokonaishinnaksi tuli: ",koko_hinta)
    sulku_kysy()