fi = open('schph.inp','r')
fo = open('schph.out','w')
def tong_cs(n):
    t = 0
    while n:
        t += n %10
        n //= 10
    return t
n = int(fi.readline())
a = []
for i in range(1,n):
    k = int(i**0.5)
    if i == k ** 2:
        a.append(i)
max_d = 0
for x in a:
    if tong_cs(x) > max_d:
        max_d = x
        x = max_d
fo.write(str(max_d))
fi.close()
fo.close()