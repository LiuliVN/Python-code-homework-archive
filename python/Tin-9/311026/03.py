with open('suaden.inp','r') as fi:
    n,k,b = map(int,fi.readline().split())
    a = list(map(int,fi.readline().split()))
dp = [0] * (n+1)
cnt = 0
ans = 0
for x in a:
    dp[x] = 1
for i in range(1,k+1):
    cnt += dp[i]
ans = cnt
for i in range(k+1,n+1):
    cnt += dp[i]
    cnt -= dp[i-k]
    ans = min(ans,cnt)
print(ans)