import sys
def summa(): 
    summa = 0
    for i in range(5):
        while True:  #Lasketaan 5 käytäjän syöttämää lukua yhteen ja tarkistetaan loopin avulla syöte
            try:
                luku = int(input("Syötä luku: "))
                if luku > 0:
                    summa += luku
                    break
            except ValueError:
                print("Virheellinen syöte! Syötä luku.")
    print("Positiivisten lukujen summa on:", summa)


def sulku_kysy():   #Kysytään haluaako käyttäjä sulkea ohjelman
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
