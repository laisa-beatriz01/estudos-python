n = int(input('Digite um número: '))
divisiveis = []

for c in range(1,n+1):
    print(c,end=' ')
    if n % c == 0:
        divisiveis.append(c)

if n % 2 != 0:
    print(f'\n{n} É um número PRIMO')
    print('Ele só pode ser dividido por 1 e por ele mesmo')


else:
    print(f'\n{n} NÃO é um número PRIMO')
    print(f'O número {n} foi divisível {len(divisiveis)} vezes')
    print(f'Números divisiveis por {n}: {divisiveis}')


