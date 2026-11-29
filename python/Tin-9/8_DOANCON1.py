n= int(input())
a = [1, 2, 3, 4, 5]
best = 1
count = 1
for i in range(1,n):
    if a[i] > a[i-1]:
        count += 1
        if count > best:
            best = count
    else:
        count = 1
print(best)