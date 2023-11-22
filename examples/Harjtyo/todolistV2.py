import json
import os
import time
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
            time.sleep(3) #3 sekunnin tauko ennenkö palataan valikkoon
#Lisää uuden tehtävä ja sen suorituspäivämäärä 'todo.json'-tiedostoon.
def Lisäys():
    tehtävä = input("Syötä uusi tehtävä: ")
    paiva = input("Syötä tehtävän suorituspäivämäärä (päivä.kuukausi.vuosi esim. 24.10.2023): ")
    if not paiva: #tarkistaa antaako käyttäjän tyjän syötteen
        print("Virheellinen päivämäärä. Tehtävää ei lisätty.")
        time.sleep(3) #3 sekunnin tauko ennenkö palataan valikkoon
        return
    try: #tarkistaa päivämäärän muodon ja antaa virheen jos ei ole oikein
        datetime.strptime(paiva, "%d.%m.%Y") 
    except ValueError:
        print("Virheellinen päivämäärämuoto. Käytä muotoa 'päivä-kuukausi-vuosi' (esim. 24.10.2023). Tehtävää ei lisätty.")
        time.sleep(3) #3 sekunnin tauko ennenkö palataan valikkoon
        return
    with open('todo.json', 'r') as f: #avataan tiedosto luku tilassa  f muuttujana
        tasks = json.load(f) #purkaa tiedoston ja tallentaa tiedot task muuttujaan
    tasks.append({"tehtävä": tehtävä, "suorituspäivä": paiva}) #lisää tehtävän tasks listaan joka on todo tiedosto
    with open('todo.json', 'w') as f: #avaa tidoston kirjotusoikeudella
        json.dump(tasks, f, indent=4) #lisää task listan json tiedostoon sisennyksen kera
    print("Tehtävä lisätty.")
    time.sleep(3) #3 sekunnin tauko ennenkö palataan valikkoon
#Etsi tietyn päivämäärän tehtävät tiedostosta ja tulosta ne.
def Löydä():
    find = input("Minkä päivämäärän haluat hakea (päivä-kuukausi-vuosi esim. 24.10.2023): ") # tehään käyttäjän etsimästä päivämäärästä muuttuja
    if not find:    #tarkistetaan syöte tyhjän syötteen varalta
        print("Virheellinen päivämäärä.")
        return
    try:  #tarkistaa päviämäärän muodon ja antaa virheen jos ei ole oikein
        datetime.strptime(find, "%d.%m.%Y")
    except ValueError:
        print("Virheellinen päivämäärämuoto. Käytä muotoa 'päivä-kuukausi-vuosi' (esim. 24.10.2023). Haku epäonnistui.")
        time.sleep(3) #3 sekunnin tauko ennenkö palataan valikkoon
        return
    with open('todo.json', 'r') as f:   #avaa tiedoston luku oikeudella
        tasks = json.load(f) #purkaa tiedoston ja tallentaa tiedot task muuttujaan
        etsi = [task for task in tasks if find == task.get('suorituspäivä')] #luodaan uusi lista joka sisältää jokaisen tehtävän päivämäärän ja tarkistaa vastaako jonkun päivämäärä 
        if not etsi:                                                        #find muuttujaa
            print("Ei tehtäviä kyseisenä päivänä.")
            time.sleep(3) #3 sekunnin tauko ennenkö palataan valikkoon
        else:
            print("Löydetyt tehtävät:")
            for i, task in enumerate(etsi, start=1): #tulostaa laskumuodossa löydetyt tehtävät
                print("{}. Tehtävä: {} (Suorituspäivämäärä: {})".format(i, task['tehtävä'], task['suorituspäivä']))
            time.sleep(3) #3 sekunnin tauko ennenkö palataan valikkoon
#Poista valittu tehtävä tiedostosta.
def Poista():
    with open('todo.json', 'r') as f: #avaa tiedoston muuttuja f:nä lukuoikeuksilla
        tasks = json.load(f) #purkaa tiedoston ja tallentaa tiedot task muuttujaan
    Tulostus() #suorittaa tuostus funktion joka tulostaa kaikki tehtävät
    valinta = input("Valitse tehtävä poistettavaksi (numero): ")  #pyydetään käyttäjää syöttää jonkun tehtävän numeron
    try:    #tarkistetaan käyttäjän syöte
        valinta = int(valinta)  #muutetaan syöte int-tyypiksi
        if 1 <= valinta <= len(tasks):  #tarkistetaan löytyykö vastaavaa tehtävä numeroa
            removed_task = tasks.pop(valinta - 1) #poistaa valitun tehtävän
            with open('todo.json', 'w') as f:
                json.dump(tasks, f, indent=4) #päivitetään tiedosto
            print("Tehtävä poistettu: {}".format(removed_task['tehtävä']))
            time.sleep(3) #3 sekunnin tauko ennenkö palataan valikkoon
        else:
            print("Virheellinen valinta.")
            time.sleep(3) #3 sekunnin tauko ennenkö palataan valikkoon
    except ValueError:
        print("Virheellinen valinta.")
        time.sleep(3) #3 sekunnin tauko ennenkö palataan valikkoon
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