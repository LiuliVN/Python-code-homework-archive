n,m,x,y = map(int,input().split())
a = list(map(int,input().split()))
b = list(map(int,input().split()))
a1 = []
b1 = []

for i in range(len(a)):
    a1.append((a[i],i))
for j in range(len(b)):
    b1.append((b[j],j))
# print(a1,b1)
count = 0
i = 0
j = 0
vt = set()
while i < n and j < m:
    if b1[j][0] < a1[i][0] - x:
        j += 1
    elif a1[i][0] - x <= b1[j][0] <= a1[i][0] + y:
        count += 1
        vt.add((a1[i][1]+1,b1[j][1]+1))
        i += 1
        j += 1
    else:
        i += 1
print(count)
for i in vt:
    print(' '.join(map(str,i)))