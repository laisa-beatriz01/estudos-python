a1 = int(input('Digite o PRIMEIRO TERMO: '))
r = int(input('Digite a RAZÃO: '))
contador = 1
termo = a1

while contador <= 10:
    print(termo, end=' -> ')
    termo += r
    contador += 1
print('PAUSA')

termos_a_mais = 1

while termos_a_mais != 0:
    termos_a_mais = int(input('Quantos termos deseja mostrar: '))
    contador_novo = 1
    contador += termos_a_mais

    while contador_novo <= termos_a_mais:
        print(termo, end=' -> ')
        termo += r
        contador_novo += 1
    print('PAUSA')

print(f'A PA foi encerrada com {contador-1} termos exibidos.')


