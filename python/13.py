n = int(input())
a1 = list(map(int,input().split()))
for i in a1:
    d = 0
    if i<2:
        continue
    for x in range(2,int(i**0.5)+1):
        if i%x == 0:
            d += 1
    if d==0:
        print(i,end=' ')
print()
b = []
for i in a1:
    if i%2 == 1:
        b.append(i)
for i in a1:
    if i%2 == 0:
        b.append(i)
print(b)

m = int(input())
for i in b:
    b.pop(3)
print(b)