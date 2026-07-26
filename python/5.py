n,k = [5,3]
a = [9,1,8,6,3]
kq=[]
for i in range(k):
    vt = a.index(min(a))
    kq.append(vt+1)
    a.pop(vt)
    a.insert(vt,max(a)+1)
print(kq)

