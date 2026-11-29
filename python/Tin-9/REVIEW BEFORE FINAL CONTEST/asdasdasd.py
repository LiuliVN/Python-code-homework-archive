n,q = map(int,input().split())
a = list(map(int,input().split()))
pref1,pref2,pref3 = [0]*(n+1),[0]*(n+1),[0]*(n+1)
for _ in range(q):
	l,r = map(int,input().split())
for i in range(n):
	if a[i] == 1:
		pref1[i] = pref[i-1] + [0]