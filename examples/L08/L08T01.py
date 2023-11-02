import sys

rekisteri = []

def rekkarit():
    while True:
        rekkari = input("Syötä rekisterinumero (tyhjä syöte lopettaa): ")
        if rekkari == "":
            break  
        rekisteri.append(rekkari)
    if rekisteri:
        rekisteri.sort()
        print(", ".join(rekisteri))
    else:
        print("Et antanut yhtään rekisterinumeroa.")

def sulku_kysy():
    while True:
        Poistu = input("Haluatko poistua? Kyllä/En: ")
        if Poistu.lower() == "kyllä":
            sys.exit()
        elif Poistu.lower() == "en":
            break
        else:
            print("En ymmärrä vastaustasi")

while True:
    rekkarit()    
    sulku_kysy()