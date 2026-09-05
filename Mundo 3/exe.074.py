from random import randint
numeros = []
for c in range(0,5):
    numeros.append(randint(0,10))
print(f'Números gerados: {numeros}')
print(f'Maior = {max(numeros)}')
print(f'Menor = {min(numeros)}')
