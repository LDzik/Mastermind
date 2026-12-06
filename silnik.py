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
    proba_gracza = interfejs.proba(n)

    wynik = ocena.check_guess(kod , proba_gracza)
    interfejs.wys_wynik(wynik, i+1)

    if kod == proba_gracza: #jeśli gracz odgadł
      interfejs.wys_status('wygrana', i+1)
      break
  else:
    interfejs.wys_status('przegrana', m, kod)

main()

