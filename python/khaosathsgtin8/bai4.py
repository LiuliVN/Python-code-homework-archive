fi = open('timso.inp','r')
fo = open('timso.out','w')
def tong_cs(n):
    t = 0
    while n:
        t += n%10
        n //= 10
    return t
n = int(fi.readline())
n_rev = int(str(n)[::-1])
y = 1
while tong_cs(y) != tong_cs(n): 
    y += 1
z = 1
while tong_cs(z+n) != tong_cs(n) + tong_cs(z): z += 1

fo.write(str(n+n_rev)+'\n')
fo.write(str(y)+'\n')
fo.write(str(z)+'\n')
fi.close()
fo.close()