n = int(input())
a = []
def fibo(n):
    if n == 1 or n == 2:return False
    else:
        a,b, = 1,1
        for i in range(3,n+1):
            a,b=b,a+b
        return b
def uoc(n):
    t = 0
    for i in range(1,int(n**0.5)+1):
        if n%i == 0:
            if i**2 == n:
                t += 1
            else:
                t += 2
    return t
for i in range(1,n):
    a.append(fibo(i))
    if fibo(i) > 25:
        break
d = 0
for i in a :
    if d < uoc(i):
        d = uoc(i)
        so=i
print(so)
    