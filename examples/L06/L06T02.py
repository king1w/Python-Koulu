import sys

def celToFah(celsius):
    fahrenheit = (celsius * 1.8) + 32
    return round(fahrenheit, 1)

def fahToCel(fahrenheit):
    celsius = (fahrenheit - 32) / 1.8
    return round(celsius, 1)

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
    try:    #Tarkistetaan käyttäjän syöte
        celsius_arvo = float(input("Syötä Celsius-asteet: "))
        fahrenheit_arvo = float(input("Syötä Fahrenheit-asteet: "))
        muunnettu_fahrenheit = celToFah(celsius_arvo)
        muunnettu_celsius = fahToCel(fahrenheit_arvo)
        print(celsius_arvo, "Celsius-astetta on ", muunnettu_fahrenheit, "Fahrenheit-astetta.")
        print(fahrenheit_arvo, "Fahrenheit-astetta on ", muunnettu_celsius, "Celsius-astetta.")
        sulku_kysy()
    except ValueError:
        print("Virhe!! syötä decimaali tai kokonaisluku.")