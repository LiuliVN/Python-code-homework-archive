with open("4.inp","r") as f:
    n = 13
if n < 2 : print(0)
else:
    count = 0
    for i in range(2,int(n**0.5)+1):
        if n % i == 0:
            count += 1
if count == 0:
    print(1)
else:
    print(0)
