n,k = map(int,input().split())
a = list(map(int,input().split()))
# min_val = min(a)
# max_val = max(a)
# ans = min_val
# while min_val <= max_val:
	# mid = (min_val+max_val) // 2
	# count = 0
	# for i in a:
		# if i >= mid:
			# count += 1
	# if count >= 2*k:
		# ans = mid
		# min_val = mid + 1
	# else:
		# max_val = mid - 1
# ans_k = [x for x in a if x > ans]
# for x in a:
	# if x == ans and len(ans_k) < 2 * k:
		# ans_k.append(x)
# print(sum(ans_k[:k])+sum(ans_k[k:]))
# 
ans = []
s = sum(a[:k])
for i in range(k,n):
    s = s-a[i-k] + a[i]
    ans.append(s)
print(ans)
# left = 0
# t=sum(ans[:k])
# maxx = float('-inf')
# for i in range(k,n):
#     t = t - ans[i-k] + a[i]
#     maxx = max(t,maxx)
# print(maxx)

t = 0
l = 0
maxx = float('-inf')
for r in range(len(ans)):
    t += ans[r]
    if r-l+2 == k:
        maxx = max(t,maxx)
        t-=ans[l]
        l+=1
print(maxx)
