print('Comparando dois números\n')

n1 = int(input('Digite um número inteiro: '))
n2 = int(input('Digite outro número inteiro: '))

if n1 > n2:
    print(f'{n1} é maior que {n2}.')

elif n1 < n2:
    print(f'{n2} é maior que {n1}.')

else:
    print(f'{n1} e {n2} são iguais.')