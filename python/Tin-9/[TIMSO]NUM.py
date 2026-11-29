k = int(input())
choice = 1
def uoc_nt(n):
    a = []
    for i in range(2,n+1):
        if n % i == 0:
            count = 0

        for j in range(1,i+1):
            if i % j ==0:
                count += 1
            if count == 2:
                a.append(i)
    return a

def nt(n):
    if n < 2: return False
    if n == 2: return True
    for i in range(2,int(n**0.5)+1):
        if n % i == 0:
            return False
    return True 
a = [i for i in range(1,k+1) if nt(i)]
# 
# de quy
def tim(i, count, ans):
     if count == k:
         print(ans)
         return True
     if count > k or i == len(a):
         return False
     if tim(i + 1, count + a[i], ans + [a[i]]):
         return True
     if tim(i + 1, count, ans):
         return True
     return False
 
tim(0, 0, [])
     
a1=[0,1,2,3,4,5,6]
def sangnt(n):
	dp = [1] * (n+1)
	dp[0] = dp[1] = 0
	a = []
	for i in range(2,int(n**0.5)+1):
		if dp[i] == 1:
			for q in range(i*i,n+1,i):
				dp[q] = 0
	for i in range(2,n):
		if dp[i] == 1:
			a.append(i)
	return a
b = sangnt(k)
count = 0
for i in b:
	if i % 2 == 0: i = 2
	else:
		i = 3
	t = k - i
	
	for j in b:
		if i != j and t-j in b and i < j < t-j: 
			print(i,' ',j,' ',t-j)	
			count += 1
if count == 0:
	print(0)