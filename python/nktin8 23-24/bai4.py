fi = open('chuoi.inp','r')
fo = open('chuoi.out','w')
def doi_xung(s):
    if s == s[::-1]:
        return True
    return False 
s = fi.readline()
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
print(s)
res = []
curr = ''
for i in s:
    if i.isdigit():
        curr += i
    else:
        if curr:
            res.append(int(curr))
            curr = ""
if curr:
    res.append(int(curr))
print(sum(res))
s2 = set(s)
print(ans)
fi.close()
fo.close()