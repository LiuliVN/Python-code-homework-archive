s = 'AbcabA12321ABCcba'
print(len(set(s)))
def dx(s):
    if s == s[::-1]:
        return True
    else:
        return False
def subb(s):
    ans = set()
    for i in range(len(s)):
        for j in range(i,len(s)+1):
            ans.add(s[i:j+1])
    return ans
maxx = float('-inf')
for i in subb(s):
    if dx(i):
        maxx = max(maxx,len(i))
print(maxx)