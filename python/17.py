n = int(input())
def sang_nt(n):
    sang = [1] * (n+1)
    sang[0] = sang[1] = 0
    for i in range(2,int(n**0.5)+1):
        if sang[i] == 1:
            for i in range(i*i,n+1,i):
                sang[i] = 0
    a = []
    for i in range(1,n+1):
        if sang[i] == 1:
            a.append(i)
    return a
print(sang_nt(n))