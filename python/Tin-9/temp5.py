with open("4.inp","r") as f:
    n = int(f.readline())
t = 0
for i in range(1,int(n**0.5)+1):
    if n % i == 0:
        if i**2 == 0:
            if i*i == n:
                t += i
            else:
                t += i+n//i
if t == 2*n:
    print(1)
else:
    print(0)