# bai nay dung 2 pointer

n = int(input())
a = list(map(int,input().split()))
a.sort()
count = 0
# dem so luong tam giac
for i in range(n-2):
    left = i + 1
    right = n-1
    while left < right:
        if a[i] + a[left] > a[right]:
            count += right - left
            right -= 1
        else:
            left += 1
print(count)

for i in range(n-1,1,-1):
    if a[i-2] + a[i-1] > a[i]:
        print(a[i-2]+a[i-1]+a[i])
        break 
