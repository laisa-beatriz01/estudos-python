print('-='*30)
valores = []
escolha = ''

while escolha != 'n':
    valores.append(int(input('Digite um valor: ')))

    #validação
    escolha = str(input('Deseja continuar? [S/N] ')).lower().strip()[0]

    #tratamento de input
    while escolha not in 'SsNn':
        escolha = input('Deseja continuar? [S/N] ').lower().strip()[0]

#oganizando em ordem decrescente
valores.sort(reverse=True)

print('-='*30)
print(f'Você digitou {len(valores)} elementos.')
print(f'Os valores em ordem decrescente foram {valores}')
print(f'O valor 5 FAZ PARTE da lista' if 5 in valores else 'O valor 5 NÃO ESTÁ na lista.')