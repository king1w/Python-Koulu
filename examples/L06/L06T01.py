import sys

def aika(sekunnit):
    tunnit = sekunnit // 3600
    minuutit = (sekunnit % 3600) // 60
    sekunnit_jaljella = sekunnit % 60
    aika_muoto = f"{tunnit:02}:{minuutit:02}:{sekunnit_jaljella:02}"
    return aika_muoto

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
    try:
        sekunnit = int(input("Syötä sekunnit: "))
        muotoiltu_aika = aika(sekunnit)
        print(muotoiltu_aika)
        sulku_kysy()
    except ValueError:
        print("Virhe!! Syötä sekunnit kokonaislukuna")