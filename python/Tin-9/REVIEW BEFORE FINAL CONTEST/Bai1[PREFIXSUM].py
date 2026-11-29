n,k = map(int,input().split())
a = list(map(int,input().split()))
dp = [0] * (n+1)
total_sum = 0
maxx = float('-inf')
for i in range(n):
    total_sum = sum(a[i:k])
    if total_sum > maxx:
        maxx = total_sum
print(maxx)

## WA-TLE