print('Sequência de Fibonacci')
n = int(input('Quantos termos deseja mostrar: '))
t1 = 0
t2 = 1
resultado = [0]
contador = 1
while contador < n:
    t1, t2 = t2, t1 + t2
    resultado += [t1]
    contador += 1
print(resultado, 'FIM')
