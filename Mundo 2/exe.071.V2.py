saldo = int(input('Digite um valor para sacar: R$'))
cedula_atual = 50
notas = 0
while True:
    if saldo >= cedula_atual:
        saldo -= cedula_atual
        notas += 1
    else:
        if notas > 0:
            print(f'Notas de R$50: {notas}')
        cedula_atual = 20
        notas = 0
        while saldo >= cedula_atual:
            saldo -= cedula_atual
            notas += 1
        else:
            if notas > 0:
                print(f'Notas de R$20: {notas}')
            cedula_atual = 10
            notas = 0
            while saldo >= cedula_atual:
                saldo -= cedula_atual
                notas += 1
            else:
                if notas > 0:
                    print(f'Notas de R$10: {notas}')
                cedula_atual = 1
                notas = 0
                while saldo >= cedula_atual:
                    saldo -= cedula_atual
                    notas += 1
                else:
                    if notas > 0:
                        print(f'Notas de R$1: {notas}')
                break




