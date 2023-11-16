import sys

rekisteri = []

def rekkarit(): #ohjelma jossa tehdään lista rekisterinumeroista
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

def sulku_kysy():   #kysytään haluaako käyttäjä sulkea ohjelman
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