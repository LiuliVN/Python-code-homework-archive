a = list(map(int,input().split()))

for x in a:
    tong_uoc = 0  
    for j in range(1, x + 1):
        if x % j == 0:
            tong_uoc += j
            
    if tong_uoc == 2 * x:
        print(x, end=' ')
        