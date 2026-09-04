from time import sleep
n1 = int(input('Digite o primeiro número: '))
n2 = int(input('Digite o segundo numero: '))

while True:
    sleep(0.80)
    print('-=-' * 10)
    escolha = int(input('[1] Somar\n[2] Multiplicar\n[3] Maior\n[4] Novos números\n[5] Sair\nQual a sua escolha: '))

    if escolha == 1:
        print(f'SOMA: {n1} + {n2} = {n1 + n2}')

    elif escolha == 2:
        print(f'MULTIPLICAÇÃO: {n1} * {n2} = {n1 * n2}')

    elif escolha == 3:
        if n1 > n2:
            print(f'MAIOR: {n1} é MAIOR que {n2}')

        else:
            print(f'MAIOR: {n2} é MAIOR que {n1}')

    elif escolha == 4:
        n1 = int(input('Digite o primeiro novo numero: '))
        n2 = int(input('Digite o segundo novo numero: '))

    elif escolha == 5:
        print('Finalizando...')
        break

    else:
        print('Valor inválido, reiniciando...')

print('Fim do programa!')