import sys

def laske_tyylipisteet(pisteet):
    if len(pisteet) < 5:
        return "Liian vähän pisteitä annettu."
    pisteet.sort()  # Järjestä pisteet nousevaan järjestykseen
    pisteet = pisteet[1:-1]  # Poista pienin ja suurin piste
    tyylipisteet = sum(pisteet)  # Laske tyylipisteiden summa
    return tyylipisteet

# Pyydä tuomareiden pisteet
def pisteet():
    pisteet = []
    for i in range(5):
        try:
            piste = int(input(f"Anna tuomarin {i + 1} pisteet: "))
            pisteet.append(piste)
        except ValueError:
            print("Virheellinen syöte. Syötä pisteet kokonaislukuna")
    tyylipisteet = laske_tyylipisteet(pisteet)
    if isinstance(tyylipisteet, int):
        print("Tyylipisteiden summa (ilman pienintä ja suurinta pistettä): ",tyylipisteet)
    else:
        print(tyylipisteet)

def sulku_kysy():
    while True:
        Poistu = input("Haluatko poistua? Kyllä/En: ")
        if Poistu.lower() == "kyllä":
            sys.exit()
        elif Poistu.lower() == "en":
            break
        else:
            print("En ymmärrä vastaustasi")

while True:
    pisteet()
    sulku_kysy()