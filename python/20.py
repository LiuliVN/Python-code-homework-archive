def ucln(a,b):
    while b:
        a,b = b,a%b
    return a
def bcnn(a,b):
    return a*b // ucln(a,b)
x,y,p,q = list(map(int,input().split()))
print(bcnn(bcnn(x,y),bcnn(p,q)))
