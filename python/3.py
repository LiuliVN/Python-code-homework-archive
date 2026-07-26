n = 8
a = [9,8,12,10,5,2,8,7]
avg = sum(a)//n
t = 0
for i in range(n):
    if a[i] > avg:
        t += a[i] - avg
print(t)