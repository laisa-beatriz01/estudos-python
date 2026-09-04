velocidade = int(input("Qual a velocidade do carro? "))
if velocidade > 80:
    print(f'Sua velocidade é de {velocidade} km/h passando do limite, portanto, será multado em {(velocidade - 80) * 7:.2f} reais')
else:
    print('Você está no limite de velocidade')
print('Tenha um bom dia!')