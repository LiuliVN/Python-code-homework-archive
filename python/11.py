n = int(input())
a = list(map(int,input().split()))
a1 = []
for x in a:
    if x not in a1:
        a1.append(x)
print(len(a1))
d,max_d = 1,1
max_t = a[0]
a.sort()
for i in range(len(a)-1):
    if a[i]==a[i+1]:
        d += 1
    else:
        d = 1
    if d > max_d: #muon lon nhat thi >= nguoc lai thi >
        max_d = d
        max_t = a[i]
print(max_t)
