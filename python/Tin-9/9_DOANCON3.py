fi = open("DC.inp","r")
fo = open('DC.out','w')
n = int(fi.readline())
a = list(map(int,fi.readline().split()))
#sudung a[0] hoac la float('-inf')
max_t = a[0]
t = 0
for i in a:
    t += i
    if t > max_t:
        max_t = t
    if t < 0:
        t = 0

fo.write(str(max_t))
print(max_t)
fi.close()
fo.close()