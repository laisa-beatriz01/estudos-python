from math import sqrt
co = float(input('Digite o valor do cateto oposto: '))
ca = float(input('Digite o valor do cateto adjacente: '))
h = sqrt((co**2 + ca**2))
print(f'O triângulo que tem o cateto oposto de {co} e o adjacente {ca} tem a hipotenusa de {h:.2f}')
