import sys

def nimi_sekoilu(): #kysytyään etunimi ja sukunimi 
    etunimi = str(input("Anna etunimi: "))
    sukunimi = str(input("Anna Sukunimi: "))
    for a in etunimi:
        muunnos = etunimi[0]  #tehdään muuttuja jossa on etunimen ensimmäinen kirjain
        print(muunnos,end='') #tulostetaan etunimen eka kirjain ilman rivinvaihtoa
    print(" ",sukunimi[::-1], end=' ')  #Tulostetaan sukunimi takaperin



def sulku_kysy():   #kysytään haluaako käyttäjä sulkea ohjelman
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
    nimi_sekoilu()
    sulku_kysy()
