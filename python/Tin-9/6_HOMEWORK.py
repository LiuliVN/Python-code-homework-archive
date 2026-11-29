n,s = map(int,input().split())
a = list(map(int,input().split()))
a.sort()
count = 0
for i in range(n):
    if s >= a[i]:
        count += 1
        s += a[i]
    else:
        break
print(count)