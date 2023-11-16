import sys

def luku(luku1):
    global tulos  #muutetaan tulos muuttuja globaaliksi
    if luku1 == 10 or luku1 == 20:
        tulos = "Luku on 10 tai 20"
    elif luku1 == 100 or luku1 == 200:
        tulos = "Luku on 100 tai 200"       
    else:
        tulos = luku1

def sulku_kysy():  #kysytään haluaako käyttäjä ulkea ohjelman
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
    try:
        luku1 = int(input("Syötä kokonaisluku: "))
        luku(luku1)
        print(tulos)
        sulku_kysy()
    except ValueError:
        print("Virhe: Syötteen tulee olla kokonaisluku.")