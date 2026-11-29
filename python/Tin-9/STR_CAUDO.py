with open('STR_CAUDO.INP','r') as fi:
    t = fi.readline().strip()
def nt(n):
    if n < 2: return False
    else:
        for i in range(2,int(n**0.5)+1):
            if n % i == 0:
                return False
        return True

def sub(t):
    n = len(t)
    ans = set()
    for i in range(n):
        for j in range(i,n+1):
            ans.add(t[i:j])
    return ans
   
def tach_so(t):
    temp = ''
    ans = []
    for i in t+' ':
        if i.isdigit():
            temp += i
        else:
            if temp:
                for j in sub(temp):
                    ans.append(j)
                temp=''
    return ans 

maxx=float('-inf')
ans = []
for i in tach_so(t):
    ans.append(int(i))
print(ans)
# print(maxx)

#
#     with open('STR_CAUDO.OUT','w') as fo:
#         fo.write(str(result))
# main()