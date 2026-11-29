n = int(input())
a = list(map(int,input().split()))
maxx = a[0]
ans = 0
for i in range(1,n):
	ans = max(maxx,a[i]-maxx)
	maxx = max(ans,a[i])
print(ans)