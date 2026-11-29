s = 'ad1fg5ft@23ghaX7#h'
def tach_so(s):
    result = []
    temp = ''
    for i in s:
        if i.isdigit():
            temp += i
        else:
            if temp:
                result.append(int(temp))
                temp = ''
    if temp:
        result.append(int(temp))
    return result

def nt(n):
    if n < 2: return False
    if n == 2 : return True
    for i in range(2,int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def check_pass(s):
    t = h = so = db_found = 0
    db = ['!', '@', '#', '$', '^', '&', '*', '(', ')', '%']
    for i in s:
        if i.islower():
            t += 1
        elif i.isupper():
                h += 1
        elif i.isdigit():
            so += 1
        elif i in db:
            db_found += 1
    if t and h and so and db_found:
        return True
    else: return False
    
def pass_(s1):
    sub = set()
    for i in range(len(s1)-7):
        sub.add(s1[i:i+8])
    for i in sub:
        if check_pass(i):
            return i
    return -1

def main():
    num = tach_so(s)
    print(max([i for i in num if nt(i)]))
    print(pass_(s))
if __name__ == "__main__":
    main()