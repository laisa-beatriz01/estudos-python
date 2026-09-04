valor = int(input('Digite um valor para calcular seu FATORIAL: '))
resultado = 1
print(f'{valor}! = ', end='')
for c in range(valor, 0, -1):
    print(c, end=' ')
    print(' x ' if c > 1 else ' = ', end=' ')
    resultado *= c
print(resultado)

