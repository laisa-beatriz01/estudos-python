sexo = ''
people_18 = 0
men = 0
woman_20_less = 0
while True:
    print('-'*23)
    print('  CADASTRE UMA PESSOA')
    print('-'*23)
    idade = int(input('Idade: '))
    if idade > 18:
        people_18 += 1
    sexo = ' '
    while sexo not in 'MF':
        sexo = input('Sexo: [M/F] ').upper()[0].strip()
    if sexo == 'M':
        men += 1
    if idade < 20 and sexo == 'F':
        woman_20_less += 1
    print('-'*23)
    continuar = ' '
    while continuar not in 'SN':
        continuar = input('Quer continuar? [S/N] ').upper()[0].strip()
    if continuar == 'N':
        break
print(f'\nTotal de pessoas com MAIS DE 18 ANOS: {people_18}')
print(f'Total de HOMENS cadastrados: {men}')
print(f'Total de MULHERES com MENOS DE 20 anos: {woman_20_less}')
