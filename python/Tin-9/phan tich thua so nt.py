#input
with open("pt.inp","r") as f:
    n = int(f.readline())
#cach 1
# def nt(n):
#     i=2
#     cnt=0
#     print(n,'=',end=' ')
#     while n!=1:
#         if n%i==0:
#             print(i,end=' ')
#             n//=i
#             
#             if n>1:
#                 print('.',end=' ')
#         else:
#             i+=1
#     if n>1:
#         print(n)
# nt(100)
#cach 2
def nt(n):
    original_n = n
    fl = []
    i=2
    while i * i <= n:
        if n %i == 0:
            count = 0
            while n%i == 0:
                count += 1
                n //= i 
            if count > 1:
                fl.append(f"{i}^{count}")
            else:
                fl.append(str(i))
        i += 1
    if n > 1: fl.append(str(n))
    return f"{original_n} = " + "*".join(fl)
with open("pt.out","w")as w:
    w.write(str(nt(n)))