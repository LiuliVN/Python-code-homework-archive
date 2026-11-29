s = input()
k = int(input())

def tach_so(s):   
    ans = ''
    for i in s+' ':
        if i.isdigit():
            ans += i
    return ans
stack = []
for digit in tach_so(s):
    while stack and k > 0 and stack[-1] < digit:
        stack.pop()
                
        k -= 1
    stack.append(digit)
if k > 0:
    stack = stack[:-k]
print("".join(stack))