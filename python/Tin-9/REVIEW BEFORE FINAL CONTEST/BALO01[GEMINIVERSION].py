n,m = map(int,input().split())
vw = [(0,0)]+[tuple(map(int,input().split())) for _ in range(n)]
dp = [[0] * (m+1) for _ in range(n+1)]
for i in range(1,n+1):
    for j in range(m+1):
        dp[i][j] = dp[i-1][j]
        if j >= vw[i][1]:
            dp[i][j] = max(dp[i][j],dp[i-1][j-vw[i][1]] + vw[i][0])
print(dp[n][m])
i,j = n,m
ans = []
while i > 0 and j > 0:
    if dp[i][j] != dp[i-1][j]:
        ans.append(i)
        j -= vw[i][1]
    i -= 1
ans.reverse()
print(ans)