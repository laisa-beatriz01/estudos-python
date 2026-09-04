print('-'*15,'Solicitação de emprestimo','-'*15)
valor_casa = float(input('\nDigite o valor da casa: R$ '))
salario = float(input('Digite qual o seu salário: '))
anos_pagar = int(input('Em quantos anos você vai pagar? '))

parcela = anos_pagar * 12
prestacao = valor_casa / parcela

if prestacao > salario * 30 / 100:
    print(f'Seu emprestimo foi negado! A parcela de {prestacao:.2f} é maior que 30% do seu salário: {(salario * 30 / 100):.2f}.')

else:
    print(f'Seu emprestimo foi aprovado! 30% do seu salário: {(salario * 30 / 100):.2f} é maior que a parcela mensal: {prestacao:.2f}.', end = '')
    print('Cuide das suas finanças emmm')
