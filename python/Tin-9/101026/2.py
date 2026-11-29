fi = open('dt.inp','r')
fo = open('dt.out','w')
a,b,c = map(int,fi.readline().split())
t = 1
for i in range(a,b+1):
    t = (t*i) % c
fo.write(str(t))





fi.close()
fo.close()