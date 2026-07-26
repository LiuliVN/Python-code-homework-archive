n = int(input())
a = list(map(int,input().split()))
def sang(n):
    sang = [1] * (n+1)
    sang[0] = sang[1] = 0
    for i in range(2,int(n**0.5)+1):
        if sang[i] == 1:
            for j in range(i*i,n+1,i):
                sang[j] = 0
    a= []
    for i in range(1,n+1):
        if sang[i] == 1:
            a.append(i)
    return a

def snt(n): #test
    if n < 2: return False
    for i in range(2,int(n**0.5)+1):
        if n%i == 0:
            return False
    return True
for x in a: # test kiem tra voi ham so nguyento
    if snt(x):
        print(x,end=' ' )
print()
for i in a:
    if i in sang(max(a)+1):
        print(i,end=' ')