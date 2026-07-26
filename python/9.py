#fibbonaci
n = int(input())
if n == 1 and n == 2:
    print(1)
else:
    a,b = 1,1
    print(a,b,end=' ')
    for i in range(3,n+1):
        a,b=b,a+b
        print(b,end=' ')
        