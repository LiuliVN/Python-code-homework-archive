fi = open('count.inp','r')
fo = open('count.out','w')
n = int(fi.readline())
a = list(map(int,fi.readline().split()))
b = []
max_d = 0
for i in a:
    hien_tai = a.count(i)
    if hien_tai > max_d:
        max_d = hien_tai
        hien_tai = max_d
        num = i
pass
fo.write(str(len(set(a)))+'\n')
fo.write(str(max_d))
fi.close()
fo.close()