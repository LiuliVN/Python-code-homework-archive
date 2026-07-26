n = int(input())
a = list(map(int,input().split()))
def fibo(n):
    if n == 1 or n == 2:return 1
    a,b = 1,1
    for i in range(3,n+1):
        a,b = b,a+b
    return b
b=[]
for i in range(1,max(a)+1):
    if fibo(i)<max(a):
        b.append(fibo(i))
    else:
        break
print(b)
for i in a:
    if i in b:
        print(i,end=' ')
d=0
for i in range(len(a)):
    if a[i]%3==1:
        tg=a[i]
        a[i]=a[d]
        a[d]=tg
        d+=1
t=d
for i in range(t,len(a)):
    if a[i]%3==2:
        tg=a[i]
        a[i]=a[t]
        a[t]=tg
        t+=1
print(a)
t
