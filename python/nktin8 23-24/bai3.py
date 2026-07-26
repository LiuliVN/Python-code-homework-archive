fi = open('nttd.inp','r')
fo = open('nttd.out','w')
x = int(fi.readline())
def nt(n):
    if n < 2: return False
    for i in range(2,int(n**0.5)+1):
        if n%i == 0: return False
    return True
for i in range(1,x):
    if nt(i):
        print(i)

fi.close()
fo.close()
