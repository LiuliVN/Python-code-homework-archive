n,s = map(int,input().split())
a = list(map(int,input().split()))
a.sort()
left = 0
right = n - 1
count = 0
while left < right:
    if a[left] + a[right] > s:
        right -= 1
    elif a[left] + a[right] <= s: 
        count += right - left
        left += 1
print(count)
    