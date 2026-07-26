def so_uoc(n):
    t = 0
    for i in range(1,int(n**0.5)+1):
        if n%i == 0:
            if i*i == n:
                t += 1
            else:
                t += 2
    return t
def tong_cs(n):
    t = 0
    while n:
        t += n%10
        n //= 10
    return t
n = int(input())
do_dai = len(str(n))
a = [0**k,1**k,2**k,3**k,4**k,5**k,6**k,7**k]
t = 0
temp = n
while temp > 0:
    chu_so = temp % 10
    t = t + a[do_dai]
    temp //= 10
    
if t == n:
    print(t)
else:
    print(False)
print(so_uoc(n))

    