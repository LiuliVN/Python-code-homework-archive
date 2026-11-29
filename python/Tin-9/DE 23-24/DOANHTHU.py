x,y,d,m = map(int,input().split())
thang = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
n = d - 1
for i in range(m-1):
	n += thang[i]
week = n % 7
doanh_thu = 0

for i in range(7):
    thu = (week-5+i) % 7
    if thu == 0 or thu == 6:
        doanh_thu += y
    doanh_thu += x
print(doanh_thu)
