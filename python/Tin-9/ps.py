with open("ps.inp","r") as f:
    a,b,c,d = map(int,f.readline().split())
tu = a*b+c*d
mau = b * d
def ucln(a,b):
    while b != 0:
        a,b = b,a%b
    return a
def kq(t,m):
    ans=[]
#     t //= ucln(t,m)
#     m //= ucln(t,m)
    g = ucln(t,m)
#   ans.append((t,m))
    return f"{t // g}/{m // g}"
with open("ps.out","w") as w:
    w.write(str(kq(tu,mau)))