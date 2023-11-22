
tekstit = ["Ensimmäinen teksti", "Toinen teksti", "Kolmas teksti", "Neljäs teksti", "Viides teksti"]

while True:
    try:
        indeksi = int(input("Syötä indeksi, mihin kohtaan haluat lisätä uuden tekstin (0-4): "))
        tekstit.insert(indeksi, input("Syötä uusi teksti: "))
        break  
    except ValueError:
        print("Virhe: Syötä kelvollinen kokonaisluku.")
    except IndexError:
        print("Virhe: Indeksi ei ole kelvollinen. Syötä indeksi uudelleen.")

print("Päivitetty lista:", tekstit)
