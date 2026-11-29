n,w = map(int,input().split())
wv = [tuple(map(int,input().split())) for _ in range(n)]
dp = [0] * (w+1)
value_max = 0
for i in range(n):
	for j in range(w,wv[i][0]-1,-1):
 		dp[j] = max(dp[j],dp[j-wv[i][0]] + wv[i][1])
print(dp[w])
	
   