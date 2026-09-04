import datetime

data_nascimento = int(input('Digite em que ano você nasceu: '))
ano = datetime.date.today().year
idade = ano - data_nascimento


if idade == 18:
    print(f'''Quem nasceu em {data_nascimento} tem {idade} anos em {ano}.
Você já pode se alistar no exercíto em {ano}.''')

elif idade > 18:
    print(f'''Quem nasceu em {data_nascimento} tem {idade} anos em {ano}
Você já deveria ter se alistado no exercíto há {ano - (data_nascimento + 18)} anos atrás.
Seu alistamento foi em {data_nascimento + 18}.''')

else:
    print(f'''Quem nasceu em {data_nascimento} tem {idade} anos em {ano}
Você ainda não tem idade suficiente para se alistar no exercito.
Seu alistamento será em {data_nascimento + 18}.''')
