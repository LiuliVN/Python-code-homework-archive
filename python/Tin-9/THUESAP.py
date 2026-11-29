with open("thuesaphang.inp","r") as f:
    n = int(f.readline())
    k = int(f.readline())

total_money = k * 7

with open("thuesaphang.out","w")as w:
    if n < total_money:
        w.write(str('-1'))
    else:
        w.write(str(int(n-total_money)))

