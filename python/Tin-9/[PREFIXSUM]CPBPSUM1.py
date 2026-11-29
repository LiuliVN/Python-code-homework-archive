# fi = open('cpbpsum.inp','r')
# fo = open('cpbpsum.out','w')
n,q = map(int,input().split())
a = list(map(int,input().split()))
prefix = [0] * (n + 1)
for i in range(1,n+1):
	prefix[i] = prefix[i-1] + a[i-1]
for _ in range(q):
	k = int(input())
	print(prefix[k])
# fi.close()
# fo.close()
