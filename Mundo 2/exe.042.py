r1 = float(input('Digite o comprimento da primeira reta: '))
r2 = float(input('Digite o comprimento da segunda reta: '))
r3 = float(input('Digite o comprimento da terceira reta: '))

if r1 + r2 > r3 and r2 + r3 > r1 and r3 + r1 > r2 and r1 - r2 < r3 and r2 - r3 < r1 and r3 - r1 < r2:
    print('\nVocê PODE formar um triângulo')

    if r1 == r2 == r3:
        print('Tipo de triângulo: EQUILÁTERO')

    elif r1 == r2 or r2 == r3 or r3 == r1:
        print('Tipo de triângulo: ISOSCELES')

    else:
        print('Tipo de triângulo: ESCALENO')

else:
    print('Você NÃO PODE formar um triângulo')

