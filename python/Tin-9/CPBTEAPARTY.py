n,d = map(int,input().split())
a = [tuple(map(int,input().split())) for _ in range(n)]
# for _ in range(n):
	# i1,i2 = map(int,input().split())
	# a.append((i1,i2))
a.sort()
# for debug
# print(a)
left = 0 
ans = 0
cur = 0
for right in range(n):
	cur += a[right][1]
	while a[right][0] - a[left][0] >= d:
		cur -= a[left][1]
		left += 1
	ans = max(ans,cur)
print(ans)

# note:
# Sorted array, condition on the two ends of a range (max − min < d), maximize a range sum → two pointers. Add on the right, remove on the left while invalid, update the answer
