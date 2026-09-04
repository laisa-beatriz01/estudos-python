print('Veja os 10 primeiros termos de uma PA')
n1 = int(input('\nDigite o PRIMEIRO TERMO: '))
r = int(input('Digite a RAZÃO: '))
pa = n1 + (10 - 1) * r
for c in range(n1, pa+1, r):
    print(c,end=' -> ')
print('FIM')


