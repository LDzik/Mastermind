import random
import ocena


def generowanie_losowego_kodu(n):
  kod = []
  for i in range(n):
    liczby = random.randint(0,9)
    kod.append(liczby)
  return kod


def main():
  kod = generowanie_losowego_kodu(5)
  losowa_lista = [1, 2, 3, 4, 5]
  wynik = ocena.check_guess(kod , losowa_lista)

  print(wynik)

main()