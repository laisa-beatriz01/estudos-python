km = int(input('Qual a distância da viagem em Km: '))
if km <= 200:
    print(f'Para a distância de {km} sua passagem custará R${km*0.50:.2f}')
else:
    print(f'Para a distância de {km} sua passagem custará R${km*0.45:.2f}')


'''preço = km * 0.50 if km <= 200 else km * 0.45'''