a = int(input('Digite um valor para A: '))
b = int(input('Digite um valor para B: '))
c = int(input('Digite um valor para C: '))

maior = a
if maior < b:
    maior = b

if maior < c:
    maior = c

menor = a
if menor > b:
    menor = b

if menor > c:
    menor = c

print(f'Dentre {a, b, c} o maior valor é {maior}')
print(f'Dentre {a, b, c} o menor valor é {menor}')

