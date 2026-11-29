with open("1.inp","r") as f:
    n,m = map(int,f.readline().split())
    a = list(map(int,f.readline().split()))
    b = list(map(int,f.readline().split()))
a.sort()
b.sort()
cnt = 0
i,j = 0,0
while i < n and j < m:
    if a[i] > b[j]:
        cnt += 1
        i += 1
        j += 1
    else:
        i += 1

print(count)
with open("1.out","w") as w:
    w.write(str(cnt)+'\n')
    