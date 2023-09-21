import sys

def nimi_sekoilu():
    etunimi = str(input("Anna etunimi: "))
    sukunimi = str(input("Anna Sukunimi: "))
    for a in etunimi:
        muunnos = etunimi[0]
        print(muunnos,end='')
    print(" ",sukunimi[::-1], end=' ')



def sulku_kysy():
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
    nimi_sekoilu()
    sulku_kysy()
