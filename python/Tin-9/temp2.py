with open("4.inp","r") as f:
    n = 10
def nt(n):
    if n < 2 : return False
    for i in range(2,int(n**0.5)+1):
        if n % i == 0:
            return False 
    return True
def main():
    for i in range(2,n+1):
        if nt(i):
            print(i)




main()