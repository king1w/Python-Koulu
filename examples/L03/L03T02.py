import sys
def suurin_luku():
    while True:  #looppi jossa tarkistetaan käyttäjän syöte ja tulostetaan suurin luku
        try:
            luku1 = int(input("syötä kokonaisluku: "))
            luku2 = int(input("syötä toinen kokonaisluku: "))
            luku3 = int(input("syötä kolmas kokonaisluku: "))
            if luku1 > luku2 and luku1 > luku3:
                print("Suurin luku on: ",luku1)
                break
            elif luku2 > luku1 and luku2 > luku3:       
                print("Suurin luku on: ",luku2)
                break
            elif luku3 > luku1 and luku3 > luku2:       
                print("Suurin luku on: ",luku3)
                break
            else:
                print("Kaksi tai useampi luku on yhtäsuuria")
                break
        except ValueError:
            print("VIRHE!!")
            print("Vain kokonaisluvut on sallittu")

def sulkeminen(): #kysytään lopussa halutaanko sulkea ohjelma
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
    suurin_luku()
    sulkeminen()
