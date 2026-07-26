fi = open('sanluong.inp','r')
fo = open('sanluong.out','w')
n = int(fi.readline())
a = list(map(int,fi.readline().split()))
print(len(set(a)))
min_d = 10**6
for i in a:
    if i < min_d:
        min_d = i
        i = min_d
print(min_d)
fi.close()
fo.close()
