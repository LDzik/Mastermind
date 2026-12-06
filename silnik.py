import random
import ocena
import interfejs


def generowanie_losowego_kodu(n):
  kod = []
  for i in range(n):
    liczby = random.randint(0,9)
    kod.append(liczby)
  return kod


def main():
  n = interfejs.ilosc()
  kod = generowanie_losowego_kodu(n)
  m = 5 #ustalona liczba podejść
  #Pętla z ilością podejść:
  for i in range(m):
    proba_gracza = interfejs_proba(n)

    wynik = ocena.check_guess(kod , losowa_lista)
    interfejs.wys_wynik(wynik, i+1)

    if kod == losowa_lista: #jeśli gracz odgadł
      print("Brawo! Odgadłeś kod!")
      break
  else:
    print("Przegrałeś :(. Kod to: ", kod)

main()

