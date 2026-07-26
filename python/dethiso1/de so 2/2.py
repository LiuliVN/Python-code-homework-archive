fi = open('tinhtien.inp','r')
fo = open('tinhtien.out','w')
n = 26
a,b,c = 10000,5000,2000
if n <= 3:
    print(n*a)
elif 4 < n <= 24:
    print((a*3) + (n-3)*b)
else:
    print((a*3)+(21*b)+(n-24)*c)