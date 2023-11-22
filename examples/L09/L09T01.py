import sys
def lista_poikkeus():
    lista = [1,2,3,4,]
    try:
        del lista[5]
        print(lista)
    except IndexError:
        print("Virhe!! \nlistassa ei ole haluttua elementtiä")

def sulku_kysy():   #kysytään haluaako käyttäjä sulkea ohjelman
    while True:
        Poistu = input("Haluatko poistua? Kyllä/En: ")
        if Poistu.lower() == "kyllä":
            sys.exit()
        elif Poistu.lower() == "en":
            break
        else:
            print("En ymmärrä vastaustasi")

while True: #random
    lista_poikkeus()
    sulku_kysy()