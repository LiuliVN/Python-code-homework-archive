n = int(input())
def nt(n):
    if n < 2 : return False
    if n == 2 : return True 
    for i in range(2,int(n**0.5)+1):
        if n %i == 0:
            return False
    return True
count = 0
val = 0
for i in range(1,n+1):
    if nt(i):
        count += 1
        val += i 
print(count,' ',val)