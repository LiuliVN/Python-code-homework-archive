n,q = map(int,input().split())
a = list(map(int,input().split()))
for _ in range(q):
	l,r = map(int,input().split())
	d = {}
	for i in range(l,r+1):
		d[a[i-1]] = d.get(a[i-1],0)+1
	for k,v in d.items():
		print(v,end=' ')
	print()
	