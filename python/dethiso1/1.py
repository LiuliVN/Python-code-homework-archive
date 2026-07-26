fi = open('latgach.inp','r')
fo = open('latgach.out','w')
d = int(fi.readline())
r = int(fi.readline())
a = int(fi.readline()) #chieu dai vien gach hv
cv = (d+r) * 2
cv_viengach = 2*a
dt_viengach = a**2
dt_soviengach = (cv // cv_viengach) * (a**2)
kqdong2 = (d*r)-dt_soviengach
fo.write(str(cv // cv_viengach)+'\n')
fo.write(str(kqdong2))
fi.close()
fo.close()
