from random import randint
computer_value = randint(0, 10)
user_try = 0
print('Vou pensar em um numero entre 0 e 10, tente adivinhar!')
user_value = int(input('Digite um numero entre 0 e 10: '))
while user_value != computer_value:
    if computer_value > user_value:
        user_value = int(input('Você errou! Tente novamente com um valor MAIS ALTO: '))
    else:
        user_value = int(input('Você errou! Tente novamento com um valor MAIS BAIXO: '))
    user_try += 1
print(f'Parabéns, você acertou com {user_try} tentativas! Eu pensei no número {computer_value}!')
