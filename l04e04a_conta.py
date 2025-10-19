"""            Comentários de várias linhas     -     Prof. Barbosa
Atalhos: ctlr<d>, duplica linha. ctrl<y>, apaga linha. ctrl</>, comenta linha.

- Meet:     vbc-shqr-wxd

- Problema (não use lista):

- Desenvolva o programa que leia vários números inteiros digitados pelo
usuário e use o valor -1 como condição (flag) de saída da estrutura de
repetição. Na tela de saída, mostre a quantidade de números digitados.

- Analise o problema e verifique quais dados de entrada o usuário precisa digitar.

- Passos para resolver o problema (algoritmo):

variável ct                 # Valor inicial da variável contador
estrutura de repetição:     # início da repetição
    lê número               # Indentação obrigatória
    testa condição saída
    contador                # fim da repetição
tela de saída               # O comando volta para coluna 1

- Sintaxe do while:
...        # Os comandos antes do while são executados uma vez, na coluna 1
comandos
...
while True:                       	# Executa várias vezes
    variavel = input(“Mensagem: ”)  # Indentação obrigatória
    if variavel == 0:               # Organização em colunas
        break			            # Saí da estrutura de repetição
    comandos a serem repetidos
    # Fim do while                  # Fim da indentação
...        # Os comandos depois do while são executados uma vez, na coluna 1
comandos
...

Teste 1: Entrada: 5, 6 e -1          Saída: Quantidade de números: 2
Teste 2: Entrada: 5, 6, 7 e -1       Saída: Quantidade de números: 3
Teste 3: Entrada: 5, 6, 6, 7 e -1    Saída: Quantidade de números: 4

"""

ct = 0              # Valor inicial da variável
print('Digite [-1] para sair da repetição')
while True:  # Laço de repetição, repete enquanto condição verdadeira
    numero = int(input("Digite um número: "))  # Indentação obritória
    if numero == -1:
        break       # Sai de uma estrutura de repetição (while)
    ct = ct + 1     # ct += 1 (contador), incrementa o ct
    # Fim da estrutura de repetição "while"
print('Quantidade de números digitados:', ct)  # O comando volta para coluna 1

''' --- ALTERAÇÕES:
a. Na tela de saída, acrescente a soma dos valores digitados.       
   Teste4: Entrada: 5, 6 e -1       Saída: Quantidade de números= 2 
						 				   Soma= 11
   Teste5: Entrada: 5, 6, 7 e -1    Saída: Quantidade de números= 3 
						 				   Soma= 18
b. Refaça o programa sem usar o break

    --- DICAS:
ct = 0              # Valor inicial das variáveis               # a.
soma = 0
print('Digite [-1] para sair')
while True:  # Laço de repetição, repete enquanto condição verdadeira
    numero = int(input("Digite um número: "))  # Indentação obritória
    if numero == -1:
        break       # Sai de uma estrutura de repetição (while)
    ct = ct + 1     # ct += 1 (contador), incrementa o ct
    soma = soma + numero  # soma += numero (somador ou acumulador)
    # Fim da estrutura de repetição "while"
print('Quantidade de números digitados:', ct)  # O comando volta para coluna 1
print("Soma dos valores digitados:", soma)

ct = 0              # Valor inicial da variável                 # b
print('Digite [-1] para sair da repetição')
numero = int(input("Digite um número: "))  # Indentação obritória
while numero != -1:  # Laço de repetição, repete enquanto condição verdadeira
    ct = ct + 1     # ct += 1 (contador), incrementa o ct
    numero = int(input("Digite um número: "))  # Indentação obritória
    # Fim da estrutura de repetição "while"
print('Quantidade de números digitados:', ct)  # O comando volta para coluna 1

'''
