fi = open('chuyendichnt.inp','r')
fo = open('chuyendichnt.out','w')
n = int(fi.readline())
def nt(n):
    if n < 2: return False
    for i in range(2,int(n**0.5)+1):
        if n%i == 0:
            return False
    return True
def so_uoc(n):
    t = 2
    for i in range(2,int(n**0.5)+1):
        if n%i == 0:
            if i*i == n:
                t += 1
            else:
                t += 2
    return t
max_d = 0
for i in range(1,n):
    if nt(i):
        if so_uoc(i+2)>max_d:
            max_d = so_uoc(i+2)
            print(max_d)
            so = i
print(so)
