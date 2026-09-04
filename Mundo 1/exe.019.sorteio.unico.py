import random
'''alunos = input('Digite o nome de alunos - nome_espaço_nome: ')
alunos = alunos.split()
sorteio = random.choice(alunos)

print(f'O aluno escolhido foi {sorteio}')'''

a1 = (input('Digite o nome do primeiro aluno: '))
a2 = (input('Digite o nome do segundo aluno: '))
a3 = (input('Digite o nome do terceiro aluno: '))
a4 = input('Digite o nome do quarto aluno: ')
lista = [a1, a2, a3, a4]
sorteio = random.choice(lista)
print(f'O aluno escolhido foi {sorteio}')