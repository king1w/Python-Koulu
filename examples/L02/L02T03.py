import sys
while True:
    try:  #tehdään loopin sisään tarkistus käyttäjän syötteestä
        luku = int(input("Anna kokonaisluku: "))
        luku2 = int(input("Anna toinen kokonaisluku: "))
        summa = luku + luku2
        print("Summa:", summa)
        while True:
            Poistu = input("Haluatko poistua? Kyllä/En  ") #kysytään haluaako käyttäjä sulke ohjelman
            if Poistu == "Kyllä" or Poistu == "kyllä":
                sys.exit()
            elif Poistu == "en" or Poistu == "En":
                break
            else:
                print("En ymmärrä vastaustasi")
    except ValueError:
        print("Virhe: Syötteen tulee olla kokonaisluku.")