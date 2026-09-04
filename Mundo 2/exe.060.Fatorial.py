valor = int(input('Digite um valor para calcular seu FATORIAL: '))
contador = valor
resultado = 1

print(f'{valor}! =', end=' ')
while contador > 0:
    print(contador, end= '')
    print(' x ' if contador > 1 else ' = ', end='')
    resultado *= contador
    contador -= 1
print(resultado)


