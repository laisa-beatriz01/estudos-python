frase = str(input('Digite uma frase: ')).strip().upper().replace(' ','')
inverso = '' #Ou por fatiamento inverso = frase[::-1]

for i in range(len(frase)-1,-1,-1):
    inverso += frase[i]

if frase == inverso:
    print(f'\n{frase} ao contrário é {inverso}')
    print('Sua frase É um Palindromo!')

else:
    print(f'\n{frase} ao contrário é {inverso}')
    print('Sua frase NÃO É um Palindromo')
