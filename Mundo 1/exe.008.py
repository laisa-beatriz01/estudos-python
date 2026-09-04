valor = float(input('digite um valor: '))
km = valor / 1000
hm = valor / 100
dam = valor / 10
dc = valor * 10
cm = valor * 100
mm = valor * 1000

print(f'{valor}m = {km}km\n{valor}m = {hm}hec\n{valor}m = {dam}dam\n{valor}m = {dc}dm\n{valor}m = {cm}cm\n{valor}m = {mm}mm' )
