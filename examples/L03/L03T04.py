import sys
def arvosana_check(pisteet): #ohjelma jossa annetaan pistemäärälle arvosana
    if pisteet < 2:
        global arvosana
        arvosana = "0"
    elif pisteet < 4 and pisteet > 1:
        arvosana = "1"
    elif pisteet < 6 and pisteet > 3:
        arvosana = "2"
    elif pisteet < 8 and pisteet > 5:
        arvosana = "3"
    elif pisteet < 10 and pisteet > 7:
        arvosana = "4"
    elif pisteet > 9:
        arvosana = "5"

def sulku_kysy(): #ohjelma jossa kysytään että haluaako käyttäjä sulkea ohjelman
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
        pisteet = int(input("Syötä pisteesi: "))
        arvosana_check(pisteet)
        print(arvosana)
        sulku_kysy()
    except ValueError:
        print("Virhe: Syötteen tulee olla kokonaisluku.")