total = int(input('Qual o valor a ser sacado: R$'))
notas50 = total // 50
resto50 = total % 50

notas20 = resto50 // 20
resto20 = resto50 % 20

notas10 = resto20 // 10
resto10 = resto20 % 10

notas1 = resto10 // 1

if notas50 > 0:
    print(f'{notas50} nota(s) de R$50')
if notas20 > 0:
    print(f'{notas20} nota(s) de R$20')
if notas10 > 0:
    print(f'{notas10} nota(s) de R$10')
if notas1 > 0:
    print(f'{notas1} nota(s) de R$1')


