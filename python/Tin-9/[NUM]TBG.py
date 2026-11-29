x,y,z = map(int,input().split())
tc = ((x*z)-(y*z))/y
tcs = ((x*z)-(y*z))//y

if tc > tcs:
	print(tcs+1)
else:
	print(tcs)
	
	
	