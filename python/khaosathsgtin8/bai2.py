fi = open('timxau.inp','r')
fo = open('timxau.out','w')
s = fi.readline()
def doi_xung(s):
    if s == s[::-1]:
        return True
    return False 

s1 = len(set(s))
fo.write(str(s1)+'\n')
kq = set()
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        kq.add(s[i:j])
ans = 0
for i in kq:
    if doi_xung(i):
        ans = max(ans,len(i))
fo.write(str(ans))
fi.close()
fo.close()