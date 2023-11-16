import sys
while True:
    try: #tarkistetaan käyttäjän input
        luku = int(input("Anna kokonaisluku: "))
        luku2 = int(input("Anna toinen kokonaisluku: "))
        if luku == 0 or luku2 == 0:
            summa = luku + luku2
            erotus = luku - luku2
            tulo = luku * luku2
            print("Summa:", summa)
            print("Erotus:", erotus)
            print("Tulo:", tulo)
            print("Osamäärää ei voi laskea")
        else:
            osamäärä = luku/luku2
            summa = luku + luku2
            erotus = luku - luku2
            tulo = luku * luku2
            print("Summa:", summa)
            print("Erotus:", erotus)
            print("Tulo:", tulo)
            print("Osamäärä:", osamäärä)
        while True:  #looppi jossa kysytään halutaanko sulkea ohjelma
            Poistu = input("Haluatko poistua? Kyllä/En  ")
            if Poistu == "Kyllä" or Poistu == "kyllä":
                sys.exit()
            elif Poistu == "en" or Poistu == "En":
                break
            else:
                print("En ymmärrä vastaustasi")
    except ValueError:
        print("Virhe: Syötteen tulee olla kokonaisluku.")