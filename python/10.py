n = int(input())
a = list(map(int,input().split()))
a1 = []
for x in a:
    if x not in a1:
        a1.append(x)
print(len(a1))
d,max_d = 1,1
min_so = a[0]
a.sort()
for i in range(1,len(a)):
    if a[i] == a[i-1]:
        d += 1
    else:
        d=1
    if d>max_d:
        max_d = d
        min_so = a[i]
print(max_d,min_so)