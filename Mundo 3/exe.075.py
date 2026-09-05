numbers = []
numbers_pares = []
for n in range(0,4):
    numbers.append(int(input(f'Digite o {n+1}° valor: ')))
print(f'Você digitou os valores: {numbers}')
if numbers.count(9) > 0:
    print(f'O valor 9 apareceu {numbers.count(9)} vezes.')
else:
    print('O valor 9 NÃO está na lista.')
if numbers.count(3) > 0:
    print(f'O valor 3 apareceu pela primeira vez na posição {numbers.index(3)+1}.')
else:
    print('O valor 3 NÃO está na lista.')
for n in numbers:
    if n % 2 == 0:
        numbers_pares.append(n)
print(f'O(s) número(s) PAR(ES) foi/foram: {numbers_pares}')

