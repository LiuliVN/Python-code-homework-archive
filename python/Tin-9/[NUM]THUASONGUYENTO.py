def tsnt(n):
    i = 2
    ans = []
    while n % i == 0:
            ans.append(i)
            n //= i
    i = 3
    while i * i < n:
        if n % i == 0:
            ans.append(i)
            n//=i
        else:    
            i += 2
    if n > 1:
        ans.append(n)
    return ans

n = 476
a=[]

for i in tsnt(n):
    a.append(str(i))

for i in range(len(a)-1):
    for j in range(i,len(a)):
        if a[i] < a[j]:
            a[i],a[j] = a[j],a[i]
print(a)

ans = ''.join(map(str,a))
print(ans)