while True:
    def valor():
        valor_escolhido = int(input('Digite o número inteiro que deseja converter: '))
        return valor_escolhido

    valor_digitado = valor()

    def tabela():
        tabela_escolha = int(input('\nSelecione o tipo:\n1 - Binário\n2 - Hoctal\n3 - Hexadecimal\nDigite 1, 2 ou 3: \n'))
        return tabela_escolha

    tipo_tabela_escolhido = tabela()

    result_binario = bin(valor_digitado)[2:]
    result_hoctal = oct(valor_digitado)[2:]
    result_hexadecimal = hex(valor_digitado)[2:]

    if tipo_tabela_escolhido == 1:
        print(f'{valor_digitado} em Binário equivale a {result_binario}')
        continuar = str(input('\nDeseja continuar? [S/N]: \n')).strip().lower()[0]
        if continuar == 's':
            continue

        elif continuar == 'n':
            print('Finalizando...')
            break

        else:
            print('Valor inválido, reiniciando...\n')

    elif tipo_tabela_escolhido == 2:
        print(f'{valor_digitado} em Hoctal equivale a {result_hoctal}')
        continuar = str(input('Deseja continuar? [S/N]: ')).strip().lower()[0]
        if continuar == 's':
            continue

        elif continuar == 'n':
            print('Finalizando...')
            break

        else:
            print('Valor inválido, reiniciando...\n')

    elif tipo_tabela_escolhido == 3:
        print(f'{valor_digitado} em Hexadecimal equivale a {result_hoctal}')
        continuar = str(input('Deseja continuar? [S/N]: ')).strip().lower()[0]
        if continuar == 's':
            continue

        elif continuar == 'n':
            print('Finalizando...')
            break

        else:
            print('Valor inválido, reiniciando...\n')

    else:
        print('\nValor invalido, reiniciando...\n')



