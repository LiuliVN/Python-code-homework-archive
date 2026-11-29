fi = open('replace.inp','r')
fo = open('replace.out','w')
n = int(fi.readline())
a = []
for i in range(n):
    a.append(list(map(int,fi.readline().split())))
for i in range(n):
    