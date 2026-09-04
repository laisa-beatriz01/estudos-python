km = float(input('Qual a quantidade de km que você percorreu? '))
dias = int(input('Por quantos dias o carro foi alugado? '))
peco = (60 * dias) + (0.15 * km)
print(f'Você vai pagar R${peco:.2f}  pelo aluguel')