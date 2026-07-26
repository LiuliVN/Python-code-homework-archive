import fractions
fi = open('sovo.inp','r')
fo = open('sovo.out','w')

n,m,a,b = map(int,fi.readline().split())
so_vo = a//b
so_vo_them = so_vo//n
km1 = so_vo + so_vo_them
print(km1)
nhom = so_vo // m
tien_giam = nhom * m *b*0.2
vo_them = tien_giam // b
km2 = so_vo + vo_them
print(km2)
fo.write(str(km1)+'\n')
fo.write(str(km2)+'\n')
fi.close()
fo.close()