cont = 1
n = int(input('Digite um número: '))
continuar = input('Quer continuar? [S/N] ').upper().strip()[0]
maior = menor = soma = n
while continuar != 'N':
    n = int(input('Digite um número: '))
    continuar = input('Quer continuar? [S/N] ').upper().strip()[0]
    if n > maior:
        maior = n
    if n < menor:
        menor = n
    soma += n
    cont += 1
print(f'MAIOR: {maior}\nMENOR: {menor}\nMÉDIA: {soma / cont}\nQUANTIDADE DE N. DIGITADOS: {cont}')
