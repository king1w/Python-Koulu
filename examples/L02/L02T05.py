import sys
while True:
    try: # tarkistetaan käyttäjän syöte
        while True:
            balance = 2000
            print("Bank account balance: ", balance,"€")
            add = int(input("How many euros will be added to the balance: "))
            cents = int(input("How many cents will be added to the balance: "))
            if cents < 0 or add < 0:
                print("Ei negatiivisia lukuja")
            elif cents == 0:
                summa = balance + add
                print("Bank account balance:", summa, "€")
            else:
                true_cents = cents/100 # jaetaan sentit sadalla jos niitä on enemmän kuin 100
                summa = balance + add + true_cents
                print("Bank account balance: ",summa, "€")
                break
        while True:  #kysytään haluaako käytäjä sulkea ohjelman
            Poistu = input("Haluatko poistua? Kyllä/Ei  ")
            if Poistu == "Kyllä" or Poistu == "kyllä":
                sys.exit()
            elif Poistu == "ei" or Poistu == "Ei":
                break
            else:
                print("En ymmärrä vastaustasi")
    except ValueError:
        print("Virhe: Syötteen tulee olla kokonaisluku.")