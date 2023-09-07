import sys
def tyyppi():
    while True:
        try:
            luku = int(input("Kerro ikäsi: "))
            if luku < 0:
                print("Negatiiviset luvut ei ole sallittu")
            elif luku < 13:
                luokka = "child"
                print(luokka)
                break
            elif luku >= 13 and luku <= 19:
                luokka = "teen"
                print(luokka)
                break
            elif luku >= 20 and luku <= 65:
                luokka = "adult"
                print(luokka)
                break
            else:
                luokka = "senior"
                print(luokka)
                break
        except ValueError:
            print("Virhe: Syötteen tulee olla kokonaisluku.")

def sulkeminen():
    while True:
        Poistu = input("Haluatko poistua? Kyllä/En ")
        if Poistu == "Kyllä" or Poistu == "kyllä":
            sys.exit()
        elif Poistu == "en" or Poistu == "En":
            tyyppi()
        else:
            print("En ymmärrä vastaustasi")

tyyppi()
sulkeminen()
