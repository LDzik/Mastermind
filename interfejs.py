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

def wys_wynik(wynik, proby, status, losowy=None):
    print(f"Proba nr: {proby}")
    print(f"Wynik porownania: {wynik}")
    print(f"Na dobrej pozycji: {wynik.count(1)}")
    print(f"Na zlej pozycji: {wynik.count(-1)}")
    if status == 'wygrana':
        print(f"Wygrana! Odgadniete w {proby} probie.")
    elif status == 'przegrana':
        print(f"Przegrana! Szukany kod to: {losowy}")

  
