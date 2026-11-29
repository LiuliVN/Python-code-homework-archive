n = int(input())
a = list(map(int,input().split()))
def num_check(n):
    flag = True
    digit = n
    while n > 0:
        digit = n % 10
        if digit != 6 and digit != 8:
            return False        
        n //= 10 
    return flag 

count = 0
for num in a:
    if num_check(num):
        count += 1
print(count)