n,k = [5,3]
a = [9,1,8,6,3]
kq = []
min = 1000000
for i in range(n):
    if min > a[i]:
        min = a[i]
        vt = i
kq.append(vt+1)
a.pop(vt)
a.insert(vt,max(a)+1)
min = 1000000
for i in range(n):
    if min > a[i]:
        min = a[i]
        vt = i
kq.append(vt+1)
a.pop(vt)
a.insert(vt,max(a)+1)
min = 1000000
for i in range(n):
    if min > a[i]:
        min = a[i]
        vt = i
kq.append(vt+1)
a.pop(vt)
a.insert(vt,max(a)+1)
print(kq)
