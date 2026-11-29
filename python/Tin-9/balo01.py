n,w = map(int,input().split())
wv = [tuple(map(int,input().split())) for _ in range(n)]
dp = [0] * (w+1)
for i in range(n):
	for j in range(i,w):
		dp[j] = max(
		dp
		)
print(dp)