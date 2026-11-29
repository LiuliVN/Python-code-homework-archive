with open('mw.inp','r') as fi:
    t = int(fi.readline())
    n,k = map(int,fi.readline().split())
    a = list(map(int,fi.readline().split()))
left,best_left,best_right = 0,-1,-1
total = sum(a[:k])
best = total 
for right in range(k,n):
    total += a[right]
    total -= a[left]
    left += 1
    if total > best:
        best = total
        best_left = left
        best_right = right
if best_left != -1:
    print(a)
    print(best)
    print(a[best_left:best_right + 1])
else:
    print(-1)
