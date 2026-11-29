fi = open('CPBDEQUEGAME.inp','r')
t = int(fi.readline())
for _ in range(t):
    n,s = map(int,fi.readline().split())
    a = list(map(int,fi.readline().split()))
    temp = 0
    left = 0
    ans = 0
    for right in range(n):
        temp += a[right]
        while temp > s:
            temp -= a[left]
            left += 1
        if temp == s:
            ans = max(ans,right-left + 1)
    if ans:
        print(n-ans)
    else:
        print(-1)