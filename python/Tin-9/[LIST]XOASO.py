n,k = 5881996,4
ans = []
for i in str(n):
    while k > 0 and ans and ans[-1] < i:
        ans.pop()
        k -= 1
    ans.append(i)
    
#     k > 0:
#         ans = ans[:len(str(n))-k]

print(''.join(map(str,ans)))