import datetime

ano_atual = datetime.date.today().year
anos_nasc = []
maioridade = []
menoridade = []

for c in range(1, 8):
    ano = int(input(f'Em qual ano a {c}. Pessoa nasceu: '))
    anos_nasc.append(ano)

for repeticao in range(0, 7):
    if ano_atual - anos_nasc[repeticao] >= 18:
        maioridade.append(anos_nasc)

    else:
        menoridade.append(anos_nasc)

print(f'\nQuantidade de pessoas MAIORES de idade: {len(maioridade)}')
print(f'Quantidade de pessoas MENORES de idade: {len(menoridade)}')




