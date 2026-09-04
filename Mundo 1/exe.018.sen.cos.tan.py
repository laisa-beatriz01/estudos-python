import math
from math import radians

angulo = int(input('Digite um angulo: '))
rad = radians(angulo)
sen = math.sin(rad)
cos = math.cos(rad)
tan = math.tan(rad)

print(f'O SENO de {angulo} equivale a {sen:.2f} graus')
print(f'O COSSENO de {angulo} equivale a {cos:.2f} graus')
print(f'A TANGENTE de {angulo} equivale a {tan:.2f} graus')
