with open("fibo1.inp","r") as f:
    n = int(f.readline())
ans = None
if n == 0: ans = 0
elif n == 1: ans = 1
else:
    fibo_list = [0,1]
    a,b = 0,1
    for i in range(2,n+1):
        a,b = b,a + b
        fibo_list.append(b)
with open("fibo1.out","w") as w:
    w.write(str(fibo_list))