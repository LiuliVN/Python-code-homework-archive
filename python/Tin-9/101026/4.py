fi = open('dt.inp','r')
fo = open('dt.out','w')
n = int(fi.readline())
a = list(map(int,fi.readline().split()))
#cach 1
# def sodep(n):
#     for i in str(n):
#         if i not in ['6','8']:
#             return False
#     return True
# 
# d = 0
# for i in a:
#     if sodep(str(i)):
#         d += 1
# cach 2
def sodep(n):
    if n == 0: return False
    so_dep = True
    while n> 0:
        digit = n % 10
        if digit!= 6 and digit != 8:
            return False
            break
        n //= 10
    return True
d = 0           
for i in a:
    if sodep(i):
        print(i,end=' ')
        d += 1
print(d)





fo.write(str(d))
fi.close()
fo.close()