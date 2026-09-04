"""a = 3
b = 5
print(f'Os valores são \033[32m{a}\033[m e \033[31m{b}\033[m')"""

"""Nome = 'Laisa'
print(f'Olá, \033[4;34m{Nome}\033[m!')
"""
nome = 'Laisa'
cores = {
        'limpa':'\033[m',
         'azul':'\033[34m',
         'amarelo':'\033[33m',
         'pretobranco':'\033[7;30m'}

print(f'Olá, {cores['amarelo']}{nome}\033[m!')
