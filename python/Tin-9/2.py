
with open("2.inp","r") as f:
    s1 = f.readline().strip()
    s2 = f.readline().strip()
cnt = 0
# for i in range(len(s1)-len(s2)+1):
#     res = s1[i:i+len(s2)]
#     if res == s2:
#         cnt += 1

for i in range(0,len(s1),3):
    les = s1[i:i+len(s2)]
    if les == s2:
        cnt += 1
print(cnt)
with open("2.out","w") as w:
    w.write(str(cnt)+'\n')