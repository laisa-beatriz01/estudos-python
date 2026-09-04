r1 = float(input('Digite o comprimento da primeira reta: '))
r2 = float(input('Digite o comprimento da segunda reta: '))
r3 = float(input('Digite o comprimento da terceira reta: '))

if r1 + r2 > r3 and r2 + r3 > r1 and r3 + r1 > r2 and r1 - r2 < r3 and r2 - r3 < r1 and r3 - r1 < r2:
    print('Você PODE formar um triângulo')

else:
    print('Você NÃO PODE formar um triângulo')

