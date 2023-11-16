import sys

def keskiarvo_laskuri():    #Lasketaan arvosanojen keskiarvo
    arvosanat = []
    arvosana = 7
    while not(arvosana == ""): #looppi joka pyörii niin kauan kunnes käyttäjä antaa tyhjän syötteen
        while True:
            arvosana = input("Syötä arvosana (tyhjä syöte lopettaa): ")
            if arvosana == "":
                break
            try:    #tarkistetaan käyttäjän syöte
                arvosana = int(arvosana)
                if arvosana < 0 or arvosana > 5:
                    print("Virhe!! /n arvosana voi olla 0-5 ateikolla")
                elif arvosana >= 0 and arvosana <= 5:
                    arvosanat.append(arvosana)
            except ValueError:
                print("Virheellinen syöte!! /n yritä uudelleen")
    if arvosanat:   #tarkistetaan onko listaa olemassa
        maara = len(arvosanat)
        keskiarvo = sum(arvosanat)/maara
        arvosanat = str(arvosanat)
        print("Annoit ", maara, " arvosanaa:")
        print("Arvosanojen keskiarvo on: ", keskiarvo )
    else:
        print("Et antanut yhtään oppilaan nimeä.")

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
    keskiarvo_laskuri()    
    sulku_kysy()