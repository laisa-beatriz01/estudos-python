s = 0
c = 0
for i in range(3,501,3):
    s += i
    c = c + 1
print(s, c)

s = 0
c = 0
for i in range(1,501,2):
    if i % 3 == 0:
        s += i
        c = c + 1
print(s, c)
