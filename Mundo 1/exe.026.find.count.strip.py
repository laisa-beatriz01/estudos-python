frase = str(input('Digite uma frase: ').lower().strip())

print(f'A letra "A" se repete {frase.count('a')+1} vezes')
print(f'A letra "A" aparece pela primeira vez na posição {frase.find('a')}')
print(f'e pela última vez na posição {frase.rfind('a')}')


