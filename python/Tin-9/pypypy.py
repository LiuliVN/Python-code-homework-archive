st = input()
def nt(n):
	if n < 2 : return False
	if n == 2: return True
	for i in range(2,int(n**0.5)+1):
		if n % i == 0:
			return False
	return True
def main():
	a = []
	for i in range(len(st)):
		for j in range(i,len(st)+1):
			sub = st[i:j+1]
			if sub.isdigit():
				a.append(int(sub))
	maxx = 0
	for i in a:
		if nt(i) and maxx < i:
			maxx = i
	print(maxx)
main()