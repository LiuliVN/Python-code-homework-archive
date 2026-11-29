n,t = 7,6
a = [1,3,1,2,1,1,3]
l = maxx = s = 0
for i in range(n):
    s += a[i]
    while s >= t:
        l += 1
        s -= a[l]
        maxx = max(maxx,i-l+1)
print(maxx)
