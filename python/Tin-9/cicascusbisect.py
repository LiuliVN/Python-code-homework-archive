import bisect
# a = [1,2,3,4,5,6,7,8,9]
#    0 1 2 3 4 5 6 7 8

# k = bisect.bisect_left(a,x)
# l = bisect.bisect_right(a,x)
# print(l)
t = int(input())
 
for _ in range(t):
    n,l,r = map(int,input().split())
    a = list(map(int,input().split()))
    cnt = 0
    for i in range(n):
        k = bisect.bisect_right(a,r-a[i],i+1)
        v = bisect.bisect_left(a,l-a[i],i+1)
        cnt += k - v
    print(cnt)