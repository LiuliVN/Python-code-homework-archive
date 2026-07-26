fi = open('time.inp','r')
fo = open('time.out','w')
x,y = map(int,fi.readline().split())

t_s = int(x/y) * 3600

bd = (6*3600) + (30*60) 
tt = (x/y) * 3600
kt = int(bd+tt)
print(kt)
if kt >= 24:
    s_kt = kt // 3600 % 24
else:
    s_kt = kt // 3600
minute = (kt % 3600)//60 # hoac la kt %60 // 60
sec = kt % 60
print(s_kt,':',minute,':',sec)
fo.write(f"{s_kt:02d} {minute:02d} {sec:02d})
fi.close()
fo.close()
