valores = []
posicaoMaior = []
posicaoMenor = []
maior = menor = 0
for n in range(0, 5):
    valores.append(int(input(f'Digite um valor para a posição {n}: ')))
    if n == 0:
        maior = menor = valores[n]
    else:
        if valores[n] > maior:
            maior = valores[n]
        if valores[n] < menor:
            menor = valores[n]
for pos, v in enumerate(valores):
    if v == maior:
        posicaoMaior.append(pos)
    if v == menor:
        posicaoMenor.append(pos)
print('-='*30)
print(f'Valores digitados: {valores}')
print(f'MAIOR valor foi {maior} nas POSIÇÕES {posicaoMaior}')
print(f'MENOR valor foi {menor} nas POSIÇÕES {posicaoMenor}')
