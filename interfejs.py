n = int(input('Podaj ile ma byc cyfr: '))
def proba():
    while True:
        x = input(f"Podaj {n} cyfr: ").strip()
        if len(x) != n or not x.isdigit():
            print('Wprowadzono nieprawidlowe dane.')
        else:
            lista = []
            for i in range(n):
                lista.append(int(x[i]))
            return lista
print(proba())

  
