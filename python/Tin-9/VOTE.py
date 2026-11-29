fi = open('vote.inp','r') 
fo = open('vote.out','w')
n = int(fi.readline())
a = []
for i in range(n):
    a.append(list(fi.readline().split()))

for i in range(n):
    for j in range(n):
        print(a[i][j],end=' ')
    print()
dp = [0] * n
for i in range(n):
    for j in range(n):
        if a[i][j] == 'x':
            dp[j] += 1
maxx = max(dp)
cnt = dp.count(maxx)
print(cnt,maxx)
winners = [i+1 for i in range(n) if dp[i] == maxx]
print(winners)