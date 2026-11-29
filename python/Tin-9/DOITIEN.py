tien = int(input())
dp = [float('inf')] * (tien + 1)
dp[0] = 0

for t in range(1,tien + 1):
	for i in [5,3,2]:
		if t >= i:
			dp[t] = min(dp[t],1+dp[t-i])
print(dp[tien])