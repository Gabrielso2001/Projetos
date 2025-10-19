print("Todas as pedras de um dominó (sem repetição):")
for lado1 in range(7):
  for lado2 in range(lado1, 7):
    print(f"{lado1} - {lado2}")