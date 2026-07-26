s1 = 'sdsdsdsdsdsdsdsdsds'
y = 'sds'
count = 0
for i in range(len(s1)-2):
    ans = s1[i:i+3] #cat chuoi
    if ans == y:
        count += 1
print(count)