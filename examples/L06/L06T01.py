import sys

def time(seconds):
    # Lasketaan tunnit, minuutit ja sekunnit
    hours = seconds // 3600
    seconds %= 3600
    minutes = seconds // 60
    seconds %= 60
    
    # Muotoillaan tulosteksti niin, että tunnit ja minuutit ovat kahden numeron pituisia
    formatted_time = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    
    return formatted_time


def sulku_kysy():
    while True:
        global Poistu
        Poistu = input("Haluatko poistua? Kyllä/En: ")
        if Poistu == "Kyllä" or Poistu == "kyllä":
            sys.exit()
        elif Poistu == "en" or Poistu == "En":
            break
        else:
            print("En ymmärrä vastaustasi")
while True:
    global sekuntit
    sekuntit = 0
    try:
        sekunnit = int(input("Syötä sekunnit: "))
        break
    except ValueError:
        print("Virhe!! Syötä sekunnit kokonaislukuna")
muotoiltu_aika = time(sekuntit)
print(muotoiltu_aika)  # Tulostaa: "02:46:40"
sulku_kysy()