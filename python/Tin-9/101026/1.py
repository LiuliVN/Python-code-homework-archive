fi = open('dt.inp','r')
fo = open('dt.out','w')
n = int(fi.readline())
a = list(map(int,fi.readline().split()))
max_ = float('-inf')
for i in a:
    if i > max_:
        max_ = i
    fo.write(str(max_)+' ')
fi.close()
fo.close()