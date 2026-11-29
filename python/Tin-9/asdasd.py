with open('STR_CAUDO.INP','r') as fi:
    t = fi.readline().strip()
def nt(n):
    if n < 2: return False
    if n == 2: return True
    for i in range(2,int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

# def sub(t):
#     n = len(t)
#     ans = set()
#     for i in range(n):
#         for j in range(i,n+1):
#             ans.add(t[i:j])
#     return ans
    
# def tach_so(t):
#     temp = ''
#     ans = []
#     for i in t+' ':
#         if i.isdigit():
#             temp += i
#         else:
#             if temp:
#                 ans.append(int(temp))
#             temp=''
#     return ans 


maxx = -1
for i in range(len(t)):
    for j in range(i, len(t)):
        sub_t = t[i:j+1]
        if sub_t.isdigit():
            n = int(sub_t)
            if nt(n):
                maxx = max(maxx, n)
print(maxx)

#
#     with open('STR_CAUDO.OUT','w') as fo:
#         fo.write(str(result))
# main()
