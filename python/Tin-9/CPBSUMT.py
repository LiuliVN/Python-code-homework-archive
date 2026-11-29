n,t = map(int,input().split())
a = list(map(int,input().split()))
l = 0
s,cnt = 0,0
ans = float('-inf')
for r in range(n):
    s += a[r]
    while s > t:
        s-= a[l]
        l += 1
    cnt=max(ans,(r-l)+1)
print(cnt)