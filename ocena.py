# tlist = [1, 2, 3, 4, 5]
# ilist = [1, 2, 3, 4, 4]


def check(secret, guess):
  """
  secret - lista do porównania
  guess - wpisana przez użytkownika
  
  zwraca listę zawierającą: 
  1 - liczba na poprawnym miejscu
  -1 - liczba na niepoprawnym miejscu
  0 - nie ma tej liczby
  """
  result = []
  for i in range(len(guess)):
    if secret[i] == guess[i]:
      result.append(1)
    elif guess[i] in secret:
      result.append(-1)
    else:
      result.append(0)
  return result

def count(secret):
  counter = {}
  for x in secret:
    if x in counter:
      counter[x] += 1
    else:
      counter[x] = 1
  return counter

# print(sprawdz(tlist, ilist))
