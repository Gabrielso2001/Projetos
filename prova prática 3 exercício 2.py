ct = 0
soma = 0
menor_valor = 0
maior_valor = 0
tr = 0
print('digite [0] para sair da repetição')
while True:
    valor = int(input('digite um valor: '))
    if ct == 0:
        menor_valor = valor
        maior_valor = valor
    if valor == 0:
        break
    ct = ct + 1
    soma = soma + valor
    if valor <= menor_valor:
        menor_valor = valor
    if valor > maior_valor:
        maior_valor = valor
    if valor >= 50:
        tr += 1
media = soma / ct
print('a quantidade dos números digitados foi de: ', ct)
print('a soma dos valores digitados foi de: ', soma)
print('a media dos valores digitados foi de: ', media)
print('o maior valor digitado foi de: ', maior_valor)
print('o menor valor digitado foi de: ', menor_valor)





