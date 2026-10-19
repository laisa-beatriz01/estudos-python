resp = ''
valores = []
while resp != 'n':
    num = int(input('Digite um valor: '))
    if num in valores:
        print('Esse valor já existe na lista. Não irei adicioná-lo.')
    else:
        valores.append(num)
        print('Valor adicionado com sucesso.')
    resp = str(input('Quer continuar? [S/N]: ')).strip().lower()[0]
    while resp != 's' and resp != 'n':
        resp = str(input('Quer continuar? [S/N]: ')).strip().lower()[0]
valores.sort()
print('-='*20)
print(f'Valores digitados: {valores}')
