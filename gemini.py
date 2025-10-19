# Agora, vamos usar a estrutura condicional para verificar a idade

# Se (if) a idade for menor que 18...
idade = int(input("Digite a sua idade: "))
if idade < 18:
    print("Você é menor de idade.")

# Senão se (elif) a idade estiver entre 18 e 64 (inclusive)...
# Esta condição só é verificada se o 'if' anterior for falso.
elif idade >= 18 and idade < 65:
    print("Você é um adulto.")

# Senão (else), para todos os outros casos...
# Este bloco só é executado se tanto o 'if' quanto o 'elif' forem falsos.
else:
    print("Você é um idoso.")

print("\nFim do programa!")