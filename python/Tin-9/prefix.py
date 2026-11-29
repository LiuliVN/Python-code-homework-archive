fi = open('prefix.inp','r')
fo = open('prefix.out','w')
n,x,q = map(int,fi.readline().split())
a = list(map(int,fi.readline().split()))
dp = [0] * (len(a)+1)
a = [0] + a
for i in range(1,n+1):
    dp[i] = dp[i-1] + a[i]