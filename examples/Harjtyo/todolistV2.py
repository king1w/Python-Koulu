import json
import os
from datetime import datetime
#Tarkistetaan onko tiedostoa olemassa ja luodaan se jos sitä ei ole.
def Tiedosto():
    if not os.path.isfile('todo.json'):
        with open('todo.json', 'w') as f:
            json.dump([], f)
#Tulosta kaikki tehtävät ja niiden suorituspäivämäärät tiedostosta.
def Tulostus():
    with open('todo.json', 'r') as f:
        tasks = json.load(f) #purkaa tiedoston ja tallentaa tiedot task muuttujaan
        if not tasks:
            print("Ei tehtäviä.")
        else:
            for i, task in enumerate(tasks, start=1):
                print("{}. Tehtävä: {} (Suorituspäivämäärä: {})".format(i, task['tehtävä'], task['suorituspäivä']))
#Lisää uuden tehtävä ja sen suorituspäivämäärä 'todo.json'-tiedostoon.
def Lisäys():
    tehtävä = input("Syötä uusi tehtävä: ")
    due_date = input("Syötä tehtävän suorituspäivämäärä (päivä.kuukausi.vuosi esim. 24.10.2023): ")
    if not due_date:
        print("Virheellinen päivämäärä. Tehtävää ei lisätty.")
        return
    try: #tarkistaa päviämäärän muodon ja antaa virheen jos ei ole oikein
        datetime.strptime(due_date, "%d.%m.%Y") 
    except ValueError:
        print("Virheellinen päivämäärämuoto. Käytä muotoa 'päivä-kuukausi-vuosi' (esim. 24.10.2023). Tehtävää ei lisätty.")
        return
    with open('todo.json', 'r') as f: #avataan tiedosto luku tilassa muuttujana
        tasks = json.load(f) #purkaa tiedoston ja tallentaa tiedot task muuttujaan
    tasks.append({"tehtävä": tehtävä, "suorituspäivä": due_date})
    with open('todo.json', 'w') as f:
        json.dump(tasks, f, indent=4)
    print("Tehtävä lisätty.")
#Etsi tietyn päivämäärän tehtävät tiedostosta ja tulosta ne.
def Löydä():
    find = input("Minkä päivämäärän haluat hakea (päivä-kuukausi-vuosi esim. 24.10.2023): ")
    if not find:
        print("Virheellinen päivämäärä.")
        return
    try:  #tarkistaa päviämäärän muodon ja antaa virheen jos ei ole oikein
        datetime.strptime(find, "%d.%m.%Y")
    except ValueError:
        print("Virheellinen päivämäärämuoto. Käytä muotoa 'päivä-kuukausi-vuosi' (esim. 24.10.2023). Haku epäonnistui.")
        return
    with open('todo.json', 'r') as f:
        tasks = json.load(f) #purkaa tiedoston ja tallentaa tiedot task muuttujaan
        etsi = [task for task in tasks if find == task.get('suorituspäivä')] 
        if not etsi:
            print("Ei tehtäviä kyseisenä päivänä.")
        else:
            print("Löydetyt tehtävät:")
            for i, task in enumerate(etsi, start=1): #tulostaa laskumuodossa löydetyt tehtävät
                print("{}. Tehtävä: {} (Suorituspäivämäärä: {})".format(i, task['tehtävä'], task['suorituspäivä']))
#Poista valittu tehtävä tiedostosta.
def Poista():
    with open('todo.json', 'r') as f:
        tasks = json.load(f) #purkaa tiedoston ja tallentaa tiedot task muuttujaan
    Tulostus()
    valinta = input("Valitse tehtävä poistettavaksi (numero): ")
    try:
        valinta = int(valinta)
        if 1 <= valinta <= len(tasks):
            removed_task = tasks.pop(valinta - 1) #poistaa valitun tehtävän
            with open('todo.json', 'w') as f:
                json.dump(tasks, f, indent=4)
            print("Tehtävä poistettu: {}".format(removed_task['tehtävä']))
        else:
            print("Virheellinen valinta.")
    except ValueError:
        print("Virheellinen valinta.")
#Valikko
def valikko():
    Tiedosto()
    while True:
        print("\nTehtävien hallinta")
        print("1. Tulosta tehtävät")
        print("2. Lisää uusi tehtävä")
        print("3. Etsi tehtävät")
        print("4. Poista tehtävä")
        print("5. Lopeta ohjelma")
        valinta = input("Valinta: ")
        if valinta == "1":
            Tulostus()
        elif valinta == "2":
            Lisäys()
        elif valinta == "3":
            Löydä()
        elif valinta == "4":
            Poista()
        elif valinta == "5":
            break
        else:
            print("Virheellinen valinta.")

valikko()