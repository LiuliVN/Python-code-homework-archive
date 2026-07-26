s1 = input()
s2 = input()
d = 0
for i in s1:
    if i not in s2:
        d += 1
print(d)
max_num = -1
kq = ''
for i in s1+' ':
    if i.isdigit():
        kq += i
    else:
        if kq:
            num = int(kq)
            if num > max_num:
                max_num = num
            kq = ''
print(max_num)

max_val = 10**6
kq1 = ''
for x in s2+' ':
    if x.isdigit():
        kq1 += x
    else:
        if kq1:
            num = int(kq1)
            if num < max_val:
                max_val = num
            kq1 = ''
print(max_val)