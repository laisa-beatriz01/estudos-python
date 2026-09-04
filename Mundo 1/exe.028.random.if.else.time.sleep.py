import random
from time import sleep

valor = random.randint(1,5)
adivinha = int(input('Tente adivinhar que número eu escolhi entre 0 e 5: '))
print('Processando...')
sleep(2)
if adivinha == valor:
    print(f'Você acertou! Eu ecolhi o valor {valor}')
else:
    print(f'Você errou! Eu ecolhi o número {valor}')
