
lista = []
for i in range(5):
    x =  int(input('Podaj cyfre: '))
    if x < 0 or x > 9:
      print('Wprowadzono nieprawidlowe dane.')
      break
    else:
      lista.append(x)
else:
      print(lista)

  
