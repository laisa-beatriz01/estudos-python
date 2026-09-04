from datetime import date
print('Categoria do Competidor\n')
nascimento = int(input('Digite em qual ano você nasceu: '))
ano = date.today().year
idade = ano - nascimento

if idade <= 9:
    print(f'Você têm {idade} anos e está na categoria MIRIM.')

elif idade <= 14:
    print(f'Você têm {idade} anos e está na categoria INFANTIL.')

elif idade <= 19:
    print(f'Você têm {idade} anos e está na categoria JUNIOR.')

elif idade <= 25:
    print(f'Você têm {idade} anos e está na categoria SÊNIOR.')

else:
    print(f'Você têm {idade} anos e está na categoria MASTER.')
