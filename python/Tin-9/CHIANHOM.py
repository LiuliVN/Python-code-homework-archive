with open('CHIANHOM.INP','r') as fi:
    a = []
    for i in fi.readlines():
        a.append(i.strip())
print(a)