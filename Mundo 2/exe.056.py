mais_velho = 0
nome_do_mais_velho = ''
quant_mulheres_menos_de_20_anos = 0
idades = []
for c in range(1, 5):
    print(f'--- {c}. PESSOA ---')
    nome = input('Nome: ').strip()
    idade = int(input('Idade: '))
    genero = input('Sexo [M/F]: ').upper().strip()
    idades.append(idade)
    if idade > mais_velho: #Quem é mais velho (nome e idade)
        mais_velho = idade
        if genero in 'Mm':
            nome_do_mais_velho = nome
    if idade < 20 and genero == 'F': #Quantas MULHERES tem menos de 20 anos
        quant_mulheres_menos_de_20_anos += 1
print('A MÉDIA de todas as idades é de {:.2f}.'.format(sum(idades)/len(idades)))
print(f'O HOMEM MAIS VELHO se chama {nome_do_mais_velho} e têm {mais_velho} anos.')
print(f'Há {quant_mulheres_menos_de_20_anos} mulheres com menos de 20 anos.')
