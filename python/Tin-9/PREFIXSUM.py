def sang_nt(n):
	dp=[1] * (n+1)
	dp[0] = dp[1] = 0
	for i in range(2,int(n**0.5)+1):
		if dp[i] == 1:
			for j in range(i*i,n+1,i):
				dp[j] = 0
	a = []
	for i in range(2,n+1):
		if dp[i] == 1:
			a.append(i)
	return a
q = int(input())
for _ in range(q):
	l,r = map(int,input().split())
	cnt = len(sang_nt(r)) - len(sang_nt(l))	
	if l in sang_nt(l) or r in sang_nt(r):
		cnt += 1
	print(cnt)