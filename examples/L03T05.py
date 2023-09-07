import sys
def summa():
    while True:
        try:
            luku1 = int(input("Syötä luku: "))
            luku2 = int(input("Syötä luku: "))
            luku3 = int(input("Syötä luku: "))
            luku4 = int(input("Syötä luku: "))
            luku5 = int(input("Syötä luku: "))
        

        except:
            ValueError("Syötä kokonaisluku")

        ''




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