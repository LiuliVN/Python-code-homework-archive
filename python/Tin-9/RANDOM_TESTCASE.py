import random
fo = open('DC.inp','w')

n = int(random.randint(5,20))
fo.write(str(n)+'\n')
for i in range(n):
    fo.write(str(random.randint(-20,20))+ ' ')
