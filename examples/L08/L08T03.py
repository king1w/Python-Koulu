import sys
class Car:
    def __init__(self, merkki="", rekisterinumero="", ):
        self.merkki = merkki
        self.rekisterinumero = rekisterinumero

    def __str__(self):
        return f"{self.merkki}, {self.rekisterinumero}"
    
    def __lt__(self, other):
        return self.rekisterinumero < other.rekisterinumero
    
def custom_sort_merkki(car):
    return car.merkki

def custom_sort_rekisterinumero(car):
    return car.rekisterinumero

def autot_lista():
    rekisteri = []  #tehdään autorekisteri lista
    for i in range(3):  #kysytään kolmen auton merrki ja rekisteri numero
        rekisterinumero = input("Syötä rekisterinumero: ")
        merkki = input("Syötä merkki: ")
        auto = Car(merkki, rekisterinumero)     #tehdään annetuista tiedoista olio
        rekisteri.append(auto)  #Lisätään olio listaan

    rekisteri_sorted_by_merkki = sorted(rekisteri, key=custom_sort_merkki)
    print("Autojen tiedot aakkosjärjestyksessä automerkin mukaan:")
    for auto in rekisteri_sorted_by_merkki:
        print(auto)

    rekisteri_sorted_by_rekisterinumero = sorted(rekisteri, key=custom_sort_rekisterinumero)
    print("Autojen tiedot aakkosjärjestyksessä rekisterinumeron mukaan:")
    for auto in rekisteri_sorted_by_rekisterinumero:
        print(auto)
        
def sulku_kysy():   #kysytään haluaako käyttäjä sulkea ohjelman
    while True:
        Poistu = input("Haluatko poistua? Kyllä/En: ")
        if Poistu.lower() == "kyllä":
            sys.exit()
        elif Poistu.lower() == "en":
            break
        else:
            print("En ymmärrä vastaustasi")

while True:
    autot_lista()
    sulku_kysy()
