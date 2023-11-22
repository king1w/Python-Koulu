import sys

def tiedosto_luku():
    juuri = "auho.txt"
    try:
        file = open("C:\\" + juuri, "w")  #avataan tiedosto juurihakemistoon
        file.write("Kirjoteetaan juureen asioita")
        file.close()
    except PermissionError:
        print("Ei voi luoda tiedostoa juureen\n(Ei oikeuksia)")


tiedosto_luku()