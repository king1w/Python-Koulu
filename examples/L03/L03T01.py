import sys
def tyyppi(luokka):  #annetaan muuttujalle arvo riippuen mikä on ikä
    if luku < 0:
        print("Negatiiviset luvut ei ole sallittu")
    elif luku < 13:
        luokka = "child"
        return luokka
    elif luku >= 13 and luku <= 19:
        luokka = "teen"
        return luokka
    elif luku >= 20 and luku <= 65:
        luokka = "adult"
        return luokka
    else:
        luokka = "senior"
        return luokka

def sulku_kysy(): #tehään ohjelma joka kysyy lopussa suljetaanko ohjelma
    while True:
        global Poistu
        Poistu = input("Haluatko poistua? Kyllä/En ")
        if Poistu == "Kyllä" or Poistu == "kyllä":
            sys.exit()
        elif Poistu == "en" or Poistu == "En":
            return Poistu 
        else:
            print("En ymmärrä vastaustasi")

while True:
    try:    #tarkistetaan käyttäjän syöte
        luku = int(input("Kerro ikäsi: "))
        luokka2 = tyyppi(luku)
        print(luokka2)
        sulku_kysy()
    except ValueError:
        print("Virhe: Syötteen tulee olla kokonaisluku.")



    
