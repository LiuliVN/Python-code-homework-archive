n = int(input())
# can = [2,3,5]
# dp = [float('inf')] * (n+1)
# dp[0] = 0
# for i in range(1,n+1):
    # for c in can:
        # if i >= c:
            # dp[i] = min(dp[i],dp[i-c]+1)
# if dp[n] != float('inf'):
    # print(dp[n])
# else: print(-1)
# 
# # print(dp)
if n == 1: print(False)
else:
    r = n % 5
    if r == 0:
        print(n//5)
    elif r == 4:
        print((n//5)+2)
    else:
        print((n//5)+1)