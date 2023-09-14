import sys
import math

def neliojuuri():
#    try:
    luku = int(input("Syötä luku 1-10: "))
 #       if luku 
    neliö = math.sqrt(luku)
  #  except ValueError:
 #       print("Virheellinen syöte! Syötä luku.")
    print("luvun ",luku, "neliö on: ", neliö)


#def sulku_kysy():
 #   while True:
 #       global Poistu
  #      Poistu = input("Haluatko poistua? Kyllä/En ")
  #      if Poistu == "Kyllä" or Poistu == "kyllä":
 #           sys.exit()
  #      elif Poistu == "en" or Poistu == "En":
 #           break
 #       else:
 #           print("En ymmärrä vastaustasi")
 
neliojuuri()