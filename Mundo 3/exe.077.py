palavras = ('BLACKPINK', 'BTS', 'TWICE',
         'NEWJEANS', 'STRAYKIDS', 'GIRLSGENERATION')
for palavra in palavras:
    print(f'\n{palavra} tem as vogais ', end='')
    for letra in palavra:
        if letra.lower() in 'aeiou':
            print(f'{letra} ', end='')
   
