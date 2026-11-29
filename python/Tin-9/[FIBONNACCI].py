def fibo(n):
    if n < 1: return n
    a,b = 1,1
    for i in range(2,n):
        a,b = b,a+b
    return b
n = 13
a = []
for i in range(1,n+1):
    if fibo(i) < 100:
        a.append(fibo(i))
    else:
        a.append(fibo(i) % 100)
print(a[n-1])
print(len(set(a)))
        