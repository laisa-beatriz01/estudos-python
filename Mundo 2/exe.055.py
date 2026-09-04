pesos = []
for c in range(1, 6):
    peso = float(input(f'Digite o peso da {c}. Pessoa (Kg): '))
    pesos.append(peso)

pesos.sort()
print(f'A pessoa MAIS PESADA têm {pesos[-1]:.1f}Kg e a pessoa MAIS LEVE têm {pesos[0]:.1f}Kg')
