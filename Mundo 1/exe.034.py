salario = float(input('Digite seu salário R$: '))
if salario > 1250:
    print(f'Parabéns! Você ganhou um aumento de 10% do seu salario.\nNovo salário R${salario*1.10:.2f}')

else:
    print(f'Parabéns! Você ganhou um aumento de 15% do seu salário.\nNovo salario R${salario*1.15:.2f}')
