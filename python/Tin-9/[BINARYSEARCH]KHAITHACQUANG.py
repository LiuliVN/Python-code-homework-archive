n,s = map(int,input().split())
a = list(map(int,input().split()))
a.sort()
print(a)
def bs(a,n,k):
	left = 0
	right = max(a)
	res = 0
	while left <= right:
		mid = left + (right - left) // 2
		sum_t = 0
		for i in a:	
			if i > mid:
				sum_t += i - mid
				print(sum_t)
		if sum_t >= k:
			res = mid
			left = mid + 1
		else:
			right = mid - 1
	return res
print(bs(a,n,s))

