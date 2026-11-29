n,s = map(int,input().split())
a = list(map(int,input().split())) # 9 4 4 12 7 
a.sort()
count = 0
for i in range(n):
    if a[i] <= s:
        count += 1
        s -= a[i]
print(count)