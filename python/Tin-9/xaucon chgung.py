fi = open('cathinh.inp', 'r')
fo = open('cathinh.out', 'w')
x='AGTXAGT'
y='GAXTA'
m=len(x)
n=len(y)
dp=[[0]*(n+1) for _ in range(m+1)]
for i in range(1,m+1):
    for j in range(1,n+1):
        if x[i-1]==y[j-1]:
            dp[i][j]=dp[i-1][j-1]+1
        else:
            dp[i][j]=max(dp[i-1][j],dp[i][j-1])
fo.write(str(dp[m][n])+'\n')
i,j=m,n
ans=''
while i>0 and j>0:
    if x[i-1]==y[j-1]:
        ans+=x[i-1]
        i-=1
        j-=1
    elif dp[i][j]==dp[i][j-1]:
        j-=1
    else:
        i-=1
fo.write(ans[::-1])
        
fi.close()
fo.close()




















































