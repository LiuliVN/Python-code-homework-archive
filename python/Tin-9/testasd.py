ghe = int(input())
gia = int(input())
maxx = 0
count = 0
loi_nhuan = float('-inf')
best = 0
while ghe > 0:
	money = gia * ghe
	if money > loi_nhuan:
		loi_nhuan = money
		best = loi_nhuan
	gia += 6000
	ghe -= 5
print(best)
