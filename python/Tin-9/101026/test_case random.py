fi = open('dt.inp','r')
fo = open('dt.inp','w')
import random
a = random.randint(1,100)
b = random.randint(1,100)
fo.write(str(a)+' '+str(b)+'\n')
# fo.write(str(a)+'\n')

for i in range(a):
    x = random.randint(-100,100)
    fo.write(str(x)+ ' ')
# fo.write(str(a) + ' ' + str(b) + ' ' + str(c))
fi.close()
fo.close()