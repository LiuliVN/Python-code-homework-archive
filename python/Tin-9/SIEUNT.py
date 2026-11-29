with open('sieunt.inp','r') as fi:
    n = 9

def nt(n):
    if n < 2: return False
    if n == 2 or n == 3: return True
    if n % 3 == 0 or n % 2 == 0: return False
    for i in range(5,int(n**0.5)+1,6):
        if n %i == 0 or n % (i +2) == 0: return False
    return True
a = []

def tim(m,l):
    if l == n:
        a.append(m)
        return
    for i in range(10):
        new_m = m * 10 + i
        if nt(new_m):
            tim(new_m,l+1)

tim(0,0)

with open('sieunt.out','w') as fo:
    if a:
        fo.write(' '.join(map(str,a)))
    else:
        fo.write('0')
