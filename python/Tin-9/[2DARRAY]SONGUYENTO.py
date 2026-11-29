fi = open('snt.inp','r')
fo = open('snt.out','w')
n = int(fi.readline())
a = []
def nt(n):
    if n < 2: return False
    if n == 2 or n == 3: return True
    if n % 3 == 0 or n % 2 == 0: return False
    for i in range(5,int(n**0.5)+1,6):
        if n %i == 0 or n % (i +2) == 0: return False
    return True


for i in range(n):
    a.append(list(fi.readline().split()))
dp = [0] * n
for i in range(n):
    for j in range(n):
        if nt(a[i][j]):
            dp[i] += 1
print(max(dp))
for i in range(len(dp)):
    if dp[i] == max(dp):
        print(i+1)
