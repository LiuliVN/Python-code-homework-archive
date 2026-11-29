fi = open('bdkh.inp','r')
fo = open('bdkh.out','w')
n,k = map(int,fi.readline().split())
b = []
for i in range(n):
    x = int(fi.readline())
    b.append(x)
dp = [0] * (max(b)+1)
print(b)
for i in range(k):
    l,r,x = map(int,fi.readline().split())
    dp[l] += x
    for j in range(l+1,r+1):
        if (j - l - 1) % 2 == 0:
            dp[j] -= x
        else:
            dp[j] += x
print(dp)
for i in range(n):
    print(dp[b[i]],end=' ')