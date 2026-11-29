def main():    
    with open("testcase.inp","r") as fi:
        n,s = map(int,fi.readline().split())
        a = []
        for i in range(n):
            a.append(int(fi.readline()))
    a.sort()
    val = sum(a)- s
    #2 pointer                       
    left = 0
    right = n-1
    s1 = a[left] + a[right]
    ans = a
    while left < right:
        if s1 == val:
            a.pop(right)
            a.pop(left)
            break
        elif s1 < val:
            left += 1
            s1 = a[left] + a[right]
        else:
            right -= 1
            s1 = a[left] + a[right]
    with open("CB.out","w") as fo:
        for i in a:
            fo.write(str(i)+'\n')
main()
            