print('Cálculo da média de duas notas\n')

n1 = float(input('Primeira nota do aluno: '))
n2 = float(input('Segunda nota do aluno: '))
media = (n1 + n2) / 2

if media >= 7:
    print(f'Parabéns, você foi APROVADO com a média de {media:.1f} pontos!')

elif media >= 5:
    print(f'Você ficou em RECCUPERAÇÃO com a média de {media:.1f} pontos.')

else:
    print(f'Você foi REPROVADO com a média de {media:.1f} pontos.')
    


