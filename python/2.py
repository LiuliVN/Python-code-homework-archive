n = int(input())
a = list(map(int,input().split()))
thst = 0
for i in range(n):
    t = 0
    for j in range(1,a[i]+1):
        if a[i] % j == 0:
            t += j
        if t == 2 ** a[i]:
            thst += a[i]
print(thst)
