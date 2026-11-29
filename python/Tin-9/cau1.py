with open("CAU1.INP","r") as fi:
    a,b,c = map(int,fi.readline().split())
if (b - a + 1) >= c or ((b // c) - ((a - 1) // c) > 0):
    ans = 0
else:
    p = 1
    for i in range(a,b+1):
        p = (p*i) % c 
        if p == 0: break
    ans = p
with open("CAU1.OUT","w") as fo:
    fo.write(str(ans))