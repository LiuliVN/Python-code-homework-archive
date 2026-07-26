fi = open('donghang.inp','r')
fo = open('donghang.out','w')
n = int(fi.readline())
k = int(fi.readline())
if n%k == 0:
    fo.write(str(n//k)+'\n')
    fo.write(str(0))
else:
    fo.write(str(n//k)+'\n')
    fo.write(str(k-(n%k)))
fi.close()
fo.close()