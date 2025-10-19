soma_especifica = 0
for numero in range(1, 501):
    condicao_impar = (numero % 2 != 0)
    condicao_multiplo_de_tres = (numero % 3 == 0)
    if condicao_impar and condicao_multiplo_de_tres:
        soma_especifica += numero
print("A soma de todos os números que são ímpares e múltiplos de 3")
print(f"no intervalo de 1 a 500 é: {soma_especifica}")