fi = open('hoadon.inp','r')
fo = open('hoadon.out','w')
n = int(fi.readline())
a = 6000
b = 8000
c = 12000
if n < 5:
    fo.write(f"{(n*a)+15000}")
elif 5 < n <= 10:
    fo.write(f"{n*a}")
elif 11 <= n < 20:
    fo.write(f"{(10 * a)+(n-10)*b}")
else:
    fo.write((f"{(10*a)+((n-10)*b)+(n-20)*c}"))
fi.close()
fo.close()