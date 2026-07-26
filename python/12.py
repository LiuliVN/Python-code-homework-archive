n = int(input())
a = list(map(int,input().split()))
a1 = []
for x in a:
    if x not in a1:
        a1.append(x)
print(a1)
