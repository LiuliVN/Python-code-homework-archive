fi = open("VS.inp","r")
fo = open("VS.out","w")
n = int(fi.readline())
a = list(map(int,fi.readline().split()))
cnt = 0
for i in range(n):
    cnt += max(0,a[i]-i)
fo.write(str(cnt))
fi.close()
fo.close()