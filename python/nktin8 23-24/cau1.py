fi=open('cau1.inp','r')
fo=open('cau1.out','w')
x1,x2=map(int,fi.readline().split())
def ucln(x,y):
    while y:
        x,y=y,x%y
    return x
def bcnn(x,y):
    return x*y//ucln(x,y)
fo.write(str(bcnn(x1,x2))+'\n')
fo.write(f"{bcnn(x1,x2)//x1} {bcnn(x1,x2)//x2}")
fi.close()
fo.close()