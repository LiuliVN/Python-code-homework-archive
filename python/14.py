def snt(n):
    if n < 2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i == 0:
            return False
    return True
print(snt(10))

def sht(n): #so hoan thien
    t = 0
    for i in range(1,int(n**0.5)+1):
        if n%i == 0:
            if i**2 == n:
                t += i
            else:
                t += i + n // i
    if t == 2*n: return True
    else: return False
print(sht(6))

def fibbo(n):
    if n == 1 or n ==2 :
        return 1
    a,b = 1,1
    for i in range(3,n+1):
        a,b=b,a+b
    return b

def ucln(a,b):
    while b:
        a,b = b,a%b
    return a
def bcnn(a,b):
    return a*b//ucln(a,b)
def uoc(n):  # dem so uoc
    t = 0
    for i in range(1,int(n**0.5)+1):
        if n%i == 0:
            if i**2 == n:
                t += 1
            else:
                t += 2
    return t




#test function
print(ucln(10,100))
print(bcnn(10,100))