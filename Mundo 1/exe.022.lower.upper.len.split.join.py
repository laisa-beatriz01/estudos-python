nome = input("Digite seu nome completo: ")
nomes_separados = nome.split()
nome_junto = ''.join(nomes_separados)

print(f'Nome em maiúsculo: {nome.upper()}')
print(f'Nome em minúsculo: {nome.lower()}')
print(f'Seu nome tem {len(nome_junto)} letras ao todo')
print(f'Seu primeiro nome tem {len(nomes_separados)}letras')
