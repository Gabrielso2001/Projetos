valor_inicial = int(input("Digite o valor inicial da sequência: "))
quantidade_valores = 0

print("\n--- Sequência Gerada ---")
for numero in range(valor_inicial, -1, -1):
    print(numero, end=" ")
    quantidade_valores += 1
print(f"\n\nQuantidade de valores na sequência: {quantidade_valores}")