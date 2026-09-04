contador = somatorio = 0
n = int(input('Digite um número [999 para parar]: '))
while n != 999:
    contador += 1
    somatorio += n
    n = int(input('Digite um número [999 para parar]: '))

print(f'Você digitou {contador} números e a soma entre eles foi de {somatorio}.')


