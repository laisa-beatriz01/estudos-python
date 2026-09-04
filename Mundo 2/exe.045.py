import random

minha_escolha = int(input('''Opções: 
[0] Pedra
[1] Papel
[2] Tesoura

Qual a sua escolha: '''))

if minha_escolha == 0:
    minha_escolha = 'Pedra'

elif minha_escolha == 1:
    minha_escolha = 'Papel'

elif minha_escolha == 2:
    minha_escolha = 'Tesoura'

else:
    print('Valor Invalido')


lista = ['Pedra', 'Papel', 'Tesoura']

escolha_computador = random.choice(lista)


print(f'\nVocê escolheu {minha_escolha}')
print(f'O computador escolheu {escolha_computador}\n')


if minha_escolha == 'Pedra' and escolha_computador == 'Papel':
    print('Você perdeu :( O computador venceu!')

elif minha_escolha == 'Pedra' and escolha_computador == 'Tesoura':
    print('Você venceu! O computador perdeu :(')

elif minha_escolha == 'Papel' and escolha_computador == 'Pedra':
    print('Você venceu! O computador perdeu :(')

elif minha_escolha == 'Papel' and escolha_computador == 'Tesoura':
    print('Você perdeu :( O computador venceu!')

elif minha_escolha == 'Tesoura' and escolha_computador == 'Pedra':
    print('Você perdeu :( O computador venceu!')

elif minha_escolha == 'Tesoura' and escolha_computador == 'Papel':
    print('Você venceu! O computador perdeu :(')

else:
    print('Houve um Empate!')