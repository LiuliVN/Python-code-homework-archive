fi = open('testcase.inp','r')
fo = open('testcase.out','w')
n1,s = map(int,fi.readline().split())
b = list(map(int,fi.readline().split()))
fo.write(str(max(b)-min(b)))

fi.close()
fo.close()