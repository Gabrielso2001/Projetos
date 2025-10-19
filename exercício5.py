altura = float(input('Digite um valor para a altura em metros: '))
sexo = (input('Digite o seu sexo: '))
if sexo == 'masculino':
    print('O IMC é: ', ((72.7 * altura) - 58))
else:
    print('O IMC é: ', ((62.1 * altura) - 44.7))
