print("Combinações de dados com soma igual a sete:")
for dado1 in range(1, 7):
  for dado2 in range(1, 7):
    if dado1 + dado2 == 7:
      print(f"Dado 1: {dado1} | Dado 2: {dado2}")