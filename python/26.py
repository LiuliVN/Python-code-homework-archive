def snt(n):
    if n<2: return False
    for i in range(2,int(n**0.5)+1):
        if n%i == 0:
            return False
    return True
n = int(input())
n += 1
while True:
    if nt(i):
        print(i)
        break
    n += 1
