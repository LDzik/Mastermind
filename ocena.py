list = [1, 2, 3, 4, 5]
ltest = [3, 1, 6, 4, 9]

for i in range(len(ltest)):
  x = ltest[i]
  try:
    if list.index(x) == i:
      print(1)
    else:
      print(-1)
  except ValueError:
    print(0)
