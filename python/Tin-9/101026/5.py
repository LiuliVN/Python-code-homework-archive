fi = open('dt.inp','r')
fo = open('dt.out','w')
n = int(fi.readline())
a = list(map(int,fi.readline().split()))
d = 0
for i in range(n):
    for j in range(i+1,n):
        for k in range(j+1,n):
            if (a[i] + a[j] > a[k]) and (a[i] + a[k] > a[j]) and (a[j] + a[k] > a[i]):
                d += 1
                cv = a[i] + a[j] + a[k]
    fo.write(str(d)+'\n')
    fo.write(str(cv)+' ')



fi.close()
fo.close()