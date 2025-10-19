import math
x1 = float(input('Digite um valor para x1: '))
x2 = float(input('Digite um valor para x2: '))
y1 = float(input('Digite um valor para y1: '))
y2 = float(input('Digite um valor para y2: '))
distancia_total = math.sqrt((x2-x1)**2) + math.sqrt((y2-y1)**2)
print ('a distancia entre os dois pontos é de:', distancia_total)