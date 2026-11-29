a = list(map(int,input().split()))
dp = [1] * (len(a))
vet = [-1] * len(a)
for i in range(1,len(a)):
	for j in range(i):
		if a[i] > a[j] and dp[j]+1 > dp[i]:
			dp[i]=dp[j]+1
			vet[i] = j
print(max(dp))
print(dp)
t = dp.index(max(dp))
print(t)
i = t
ans = []
while i > -1:
	ans.append(a[i])
	i = vet[i]
print(ans[::-1])