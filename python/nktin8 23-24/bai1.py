fi = open('phantich.inp','r')
fo = open('phantich.out','w')

x = int(fi.readline())
def uoc_nt(n):
    while n%2 == 0:
        print(2,'*',end=' ')
        n//= 2
    for i in range(3,int(n**0.5)+1, 2):
        while n%i == 0:
            print(i,end=' ')
            n //= i
            if n > 1:
                print('*',end=' ')
    if n > 2:
        print(n)
fo.write(str(x)+" =" + uoc_nt(x))
fi.close()
fo.close()
