fi = open('dt.inp','r')
fo = open('dt.out','w')
n = int(fi.readline())
a = list(map(int,fi.readline().split()))
def nt(n):
    if n < 2 : return False
    if n == 2 : return True
    for i in range(2,int(n**0.5)+1):
        if n % i == 0:
            return False
    return True
d,ans = 0,0
for i in a:
    if nt(i):
       d += 1
       ans += i

fo.write(str(d)+' '+str(ans))


fi.close()
fo.close()