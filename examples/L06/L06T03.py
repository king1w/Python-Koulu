import sys

oppilaat = []

def nimi_lista():
    while True:
        nimi = input("Syötä oppilaan nimi (tyhjä syöte lopettaa): ")
        if nimi == "":
            break  
        oppilaat.append(nimi)
    if oppilaat:
        print(f"Annoit {len(oppilaat)} nimeä:")
        print(", ".join(oppilaat))
    else:
        print("Et antanut yhtään oppilaan nimeä.")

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
    nimi_lista()    
    sulku_kysy()