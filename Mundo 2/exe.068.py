from random import randint
computador = randint(0, 10)
vitorias = 0
while True:
    print('-='*10,'PAR OU ÍMPAR','-='*10)
    num = int(input('Diga um valor: '))
    soma = num + computador
    choice = ' '
    while choice not in 'PI':
        choice = input('Par ou Ímpar? [P/I]: ').strip().upper()[0]
    print('-'*25)
    print(f'Você jogou {num} e o computador jogou {computador}. Total de {soma} deu {'PAR' if soma % 2 == 0 else 'ÍMPAR'}.')
    print('-'*25)
    if choice == 'P' and soma % 2 == 0:
        vitorias += 1
        print('VOCÊ GANHOU!')
        print('Vamos jogar novamente!')
    elif choice == 'I' and soma % 2 == 1:
        vitorias += 1
        print('VOCÊ GANHOU!!')
        print('Vamos jogar novamente!')
    else:
        print('VOCÊ PERDEU!')
        print('Jogo encerrado!')
        break
print(f'Você ganhou {vitorias} vitorias')