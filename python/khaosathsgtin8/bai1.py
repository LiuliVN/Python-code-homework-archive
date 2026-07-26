fi = open('tn.inp','r')
fo = open('tn.out','w')
x1,x2 = map(int,fi.readline().split())
def ucln(a,b):
    while b:
        a,b = b,a%b
    return a 
def bcnn(a,b):
    return a*b // ucln(a,b)
an = bcnn(x1,x2)//x1
binh = bcnn(x1,x2)//x2
fo.write(str(bcnn(x1,x2))+'\n')
fo.write(str(an)+' '+str(binh))
fi.close()
fo.close()