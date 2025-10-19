ct = 0
soma = 0
tr = 0
ga = 0
print('digite [-1] para sair:')
while True:
    notas = float(input('digite uma nota: '))
    if notas == -1:
        break
    if notas >= 5:
        tr = tr + 1
    else:
        ga = ga + 1
    soma = soma + notas
    ct = ct + 1
media = soma / ct
print('quantidade de alunos que fizeram a prova: ', ct)
print('media dos alunos: ', media)
print('quantos alunos foram aprovados: ', tr)
print('quantos alunos foram reprovados: ', ga)