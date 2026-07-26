fi = open('dayso.inp','r')
fo = open('dayso.out','w')
n = int(fi.readline())
a = list(map(int,fi.readline().split()))
a1 = []
for i in a :
     if i not in a1:
         a1.append(i)
a1.sort()

def tich(n):
    t = 1
    while n:
        t *= n%10
        n //= 10
    return t
y = 1
while tich(y) != n or y <= 10:
    y += 1

fo.write(str(a1)+'\n')
fo.write(str(y))
fi.close()
fo.close()