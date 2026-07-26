fi = open('sanluong.inp','r')
fo = open('sanluong.out','w')
n = int(fi.readline())
l = list(map(int,fi.readline().split()))
fo.write(str(len(set(l)))+'\n')
max_d = 0
for i in l:
    hien_tai = l.count(i)
    if hien_tai > max_d:
        max_d = hien_tai
        hien_tai = max_d
fo.write(str(i))
fi.close()
fo.close()