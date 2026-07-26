def snt(n):
    if n<2: return False
    for i in range(2,int(n**0.5)+1):
        if n%i == 0:
            return False
    return True

def tongcs(n):
    t = 0
    while n:
        t += n%10
        n//= 10
    return t
def dn(n):
    dn = 0
    while n!= 0:
        dn = dn*10 +(n%10)
        n //= 10
    return dn
n = int(input())
a = []
for i in range(n-1,-1,-1):
    if snt(i):
        a.append(i)
max_t = 0
for i in a:
    if tongcs(i) > max_t:
        max_t=tongcs(i)
        print(i)
min_z = 10**6
for i in range(n-1,-1,-1):
    if snt(i) and dn(i) == i:
        if min_z > tongcs(i):
            min_z = tongcs(i)
            num = i
print(num)