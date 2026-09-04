largura, altura = map(float,input('Digite a largura (espaço) altura da sua parede: ').split())
area = largura * altura
tinta = area / 2

print(f'Sua parede tem {area} metros quadrados e necessita de {tinta}l de tinta')
