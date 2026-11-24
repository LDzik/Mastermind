import random

kod = []

def generowanie_losowego_kodu(kod):
  for i in range(5):
    liczby = random.randint(0,9)
    kod.append(liczby)
  return kod

print(generowanie_losowego_kodu(kod))

