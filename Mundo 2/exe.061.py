a1 = int(input('Digite o PRIMEIRO TERMO: '))
r = int(input('Digite a RAZÃO: '))
pa = a1 + (10 - 1) * r
while a1 <= pa:
    print(a1, end=' -> ')
    a1 += r
print('FIM')
