import sys

def show_info():
    print("I’m Utils.Info")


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
    show_info()
    sulku_kysy()