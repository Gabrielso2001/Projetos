"""            Comentários de várias linhas - Prof. Barbosa
Atalhos: ctlr<d>, duplica linha. ctrl<y>, apaga linha. ctrl</>, comenta linha.

- Meet: vbc-shqr-wxd

- Problema (não use lista):

- Construa o programa que encontre o menor valor de um conjunto de
valores inteiros digitados pelo usuário. Na condição de saída, use
o valor 0 (zero) que não será considerado na pesquisa.

- Analise o problema e verifique quais dados de entrada o usuário precisa digitar.

- Ideia (lógica) pra resolver o problema: preciso de quantas variáveis?
(variáveis)     Tempo1          Tempo2      Tempo3      Tempo4      Tempo5
valor (input)                   2           3           1           0
menor_valor     9999999999      2           -           1

- Passos para resolver o problema (algoritmo):

variável menor_valor            # Valor inicial da variável
estrutura de repetição:         # Início da repetição
    lê valor
    testa condição saída:
    compara o número digitado (valor) com o menor valor (menor_valor):
        atualiza ou não o menor valor
    # Fim da repetição
tela de saída                   # O comando volta para coluna 1

Teste 1: Entrada: Valor: 2, 3, 1, 0     Saída: Menor valor = 1
Teste 2: Entrada: Valor: 1, 3, 2, 0     Saída: Menor valor = 1
Teste 3: Entrada: Valor: 3, 1, 2, 0     Saída: Menor valor = 1
"""

menor_valor = 99999999          # Valor inicial da variável menor_valor
# menor_valor = float('inf')    # O maior valor possível no Python
print('Digite [0] para sair da repetição')  # Executa uma vez, na coluna 1
while True:                     # Passa várias vezes
    valor = int(input("Digite um valor: "))  # Recebe um número, na coluna 4
    if valor == 0:              # Se o valor for igual a zero
        break                   # Saí do while, encerra o laço.
    if valor < menor_valor:
        menor_valor = valor     # Atualiza a variável menor_valor.2
    # Fim da estrutura de repetição (while).
print("\nMenor valor =", menor_valor)  # Executa uma vez, volta para coluna 1

''' --- ALTERAÇÕES:
a. Mostre também a quantidade de valores digitados, na tela de saída.
b. Mostre também a soma dos valoes digitados, na tela de saída.       
c. Calcule e mostre a média aritmética dos valores digitados.
d. Digite a codição de saída de primeira. Mostre a msg: 
   "Não foi digitado nenhum número."
    Teste 4: valor: 0            Saída: Não foi digitado nenhum valor   

    --- DICAS ABAIXO:
ct = 0                                         # Antes do while   # a.
    ct = ct + 1                                # Dentro do while
print('Quantidade de valores digitados:', ct)  # Depois do while
soma = 0                                       # Antes do while   # b.
    soma = soma + valor                        # Dentro do while
print ('Soma dos valores digitados: ', soma)   # Depois do while   
media = soma / ct                              # Depois do while  # c.
print("Média:", media)     
...                           # No final, depois do fim do while  # d.
if menor == 99999999:                       
    print("Não foi digitado nenhum valor.")
else:
    print("O menor valor é: ", menor_valor)       
    print ('Quantidade de valores digitados: ', ct)
    print ('Soma dos valores digitados: ', soma)   

'''
