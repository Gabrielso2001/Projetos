par = 0
soma = 0
imp = 0
while True:
    valor = float(input('digite um valor: '))
    if valor == 0:
        break
    resto = valor % 2
    if resto == 0:
        soma = soma + valor
        par += 1
    else: imp = imp + 1
mediapar = soma / par
mediaimp = imp / par
print('a média dos valores pares é:',mediapar)
print('a média dos valores ímpares é:',mediaimp)

