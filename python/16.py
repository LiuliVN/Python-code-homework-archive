#sang nt
n = int(input())
sang = [1] * (n+1)
sang[0] = sang[1] = 0
for i in range(2,int(n**0.5)+1):
    if sang[i] == 1:
        for j in range(i*i,n+1,i):
            sang[j] = 0
for i in range(1,n+1):
    if sang[i] == 1:
        print(i,end=' ')