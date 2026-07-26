s,h,t,p = map(float,input().split())
v1 = (s/h+(s-p)/t)/2
v2 = (s/h-(s-p)/t)/2
print('%.2f'%v1)
print('%.2f'%v2)