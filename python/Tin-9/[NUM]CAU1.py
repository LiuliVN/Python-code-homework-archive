n,k = 8,4
def cnt_u(n):
    cnt = 0
    for i in range(1,int(n**0.5)+1):
        if i * i == n:
           cnt += 1
        else:
            cnt += 2
    return cnt    
for i in range(1,n+1):
    if set(cnt_u(i)):
                