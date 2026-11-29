fi = open('dt.inp','r')
fo = open('dt.out','w')
n,x = map(int,fi.readline().split())
a = list(map(int,fi.readline().split()))
cnt = 0
for i in range(1,len(a)):
    if a[i-1] + a[i] == x:
        cnt += 1
fo.write(str(cnt))




fi.close()
fo.close()