from silnik import generowanie_losowego_kodu
from ocena import check_guess

def ilosc():
    while True:
        n = input('Podaj ile ma byc cyfr: ').strip()
        if n.isdigit() and int(n) > 0:
            return int(n)
        else:
            print('Wprowadzono nieprawidlowe dane.')

def proba(n):
    while True:
        x = input(f"Podaj {n} cyfr: ").strip()
        if len(x) != n or not x.isdigit():
            print('Wprowadzono nieprawidlowe dane.')
        else:
            lista = []
            for i in range(n):
                lista.append(int(x[i]))
            return lista


  
