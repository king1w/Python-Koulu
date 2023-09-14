import sys

def laskuri():
    lukumaara = 0
    summa = 0
    while True:
        luku_str = str(input("Syötä kokonaisluku tai paina ENTER poistuaksesi: "))
        try:
            luku = int(luku_str)
            if luku >= 0:
                summa += luku
                lukumaara += 1
        except:
            if luku_str == "":
                break
            else:
                print("Virheellinen syöte! Syötä kokonaisluku.")
    print("lukuja annettu: ", lukumaara)  
    print("Positiivisten lukujen summa on: ", summa)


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
    laskuri()
    sulku_kysy()