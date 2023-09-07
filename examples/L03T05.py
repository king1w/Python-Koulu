import sys
def summa():
    while True:
        try:
            summa = 0
            global luku
            for i in range(5):
                luku = int(input("Syötä luku: "))
                if luku > 0:
                    summa += luku
            print("Positiivisten lukujen summa on: ",summa)
            break
        except:
            ValueError("Syötä kokonaisluku")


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
    summa()
    sulku_kysy()
