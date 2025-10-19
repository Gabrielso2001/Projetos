ct = 0
soma = 0
tr = 0
print ('digite [-1] para sair ')
while True:
    valores = float(input('Digite o valor: '))
    if valores == -1:
        break
    if valores > 20:
        tr = tr + 1
    ct = ct + 1
    soma = soma + valores
media = soma / ct
print('mostre a soma dos valores digitados: ', soma)
print('mostre a média dos valores: ', media)
print('mostre a quantidade de valores: ', ct)
print('mostre o valor de números maiores que 20: ', tr)