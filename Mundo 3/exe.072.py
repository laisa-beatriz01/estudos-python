valores = ('ZERO', 'UM', 'DOIS', 'TRÊS', 'QUATRO', 'CINCO', 'SEIS', 'SETE', 'OITO', 'NOVE', 'DEZ', 'ONZE', 'DOZE', 'TREZE',
           'QUATORZE', 'QUINZE', 'DEZESSEIS', 'DEZESSETE', 'DEZOITO', 'DEZENOVE', 'VINTE')
while True:
    num = int(input('Escolha um número de 0 a 20: '))
    if 0 <= num <= 20:
        break
    print(f'Tente novamente! ', end='')
print(f'Você escolheu o número {valores[num]}')
