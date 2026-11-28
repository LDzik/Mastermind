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

def wys_wynik(wynik, proby):
    znaki = ""
    for i in range(len(wynik)):
        if wynik[i] == 1:
            znaki += "+"
        elif wynik[i] == -1:
            znaki += "-"
        else:
            znaki += "0"
    print(f"Proba nr {proby}: {znaki} ('+' dobra pozycja, '-' zla pozycja, '0' brak cyfry)")

def wys_status(status, proby, losowy=None):
    if status == 'wygrana':
        print(f"Wygrana! Odgadniete w {proby} probie.")
    elif status == 'przegrana':
        kod = ""
        for x in losowy:
            kod += str(x)
        print(f"Przegrana! Szukany kod to: {kod}")

  
