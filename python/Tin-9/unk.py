p,k = 5,2
a = [250,1000,100,3000,200]
a.sort()
ans = 0
for i in range(p):
    if i % k == 0:
        ans += a[i]
print(ans)