def isthiszero(num):
    try:
        num = int(num)
        if syöte == "0":
           print("luku on nolla")
        lause = "Moro Moro"
        lause = lause + num
    except TypeError:
        print("Lukua ei voi liittää string tyyppiin")
    except ValueError:
        print("syöte ei ole luku")

syöte = input("Syötä luku: ")
tulos = isthiszero(syöte)




