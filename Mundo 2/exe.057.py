genero = str(input('Informe seu sexo [M/F]: ')).upper()[0].strip()#Considera apenas a primeira letra
while genero not in 'MmFf':
    genero = str(input('Informação inválida. Digite novamente seu sexo [F/M]: ')).strip().upper()[0]
print('Fim.')
