s = 'hooocccssssiiiiinnnnhhhh'
if s:
    s_ans = s[0]
else:
    s_ans = ""
for i in range(1,len(s)):
    if s[i] != s[i-1]:
        s_ans += s[i]
    
print(s_ans)