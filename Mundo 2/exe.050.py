valores = []
for n in range(1,7):
    num = int(input(f'Digite o {n}. número: '))
    if num % 2 == 0:
        valores.append(num)
print(f'Números PARES: {valores}')
print(f'Soma dos números PARES: {sum(valores)}')
