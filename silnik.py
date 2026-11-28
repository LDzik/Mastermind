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
  #próbny m:
  m = 5
  #Pętla z ilością podejść:
  for i in range(m):
    print("Próba", i + 1, "z", m)
    losowa_lista = [1, 2, 3, 4, 5]

    wynik = ocena.check_guess(kod , losowa_lista)
    print(wynik)

    if kod == losowa_lista: #jeśli gracz odgadł
      print("Brawo! Odgadłeś kod!")
      break
  else:
    print("Przegrałeś :(. Kod to: ", kod)

main()

