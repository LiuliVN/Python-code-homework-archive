with open("CAU2.INP","r") as fi:
    n = int(fi.readline())
    a = list(map(int,fi.readline().split()))
max_ = 0
with open("CAU2.OUT","w") as fo:
    for i in a:
        max_ = max(max_,i)
        fo.write(str(max_)+ ' ')