peso = float(input('Digite seu peso (Kg): '))
altura = float(input('Digite sua altura (m): '))
imc = peso / (altura ** 2)

if imc < 18.5:
    print(f'Seu IMC é: {imc:.2f}')
    print('Abaixo do Peso')

elif imc <= 25:
    print(f'Seu IMC é: {imc:.2f}')
    print('Peso ideal')

elif imc < 30:
    print(f'Seu IMC é: {imc:.2f}')
    print('Sobrepeso')

elif imc <= 40:
    print(f'Seu IMC é: {imc:.2f}')
    print('Obesidade')

else:
    print(f'Seu IMC é: {imc:.2f}')
    print('Obesidade Morbida')