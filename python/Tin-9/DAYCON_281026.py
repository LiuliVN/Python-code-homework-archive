fi = open("VS.inp","r")
fo = open("VS.out","w")
def nt(i):
    if i < 2: return False
    if i == 2: return True
    for n in range(2,int(i**0.5)+1):
        if i % n == 0: return False
    return True

def main():
    n = int(fi.readline())
    a = list(map(int,fi.readline().split()))
    
    count = 0
    shortest = float('inf')
    left = best_left = best_right = 0
    
    for right in range(n):
        if nt(a[right]):
            count += 1
            while count >= 3:
                #cap nhat do dai chuoi con ngan nhat
                if right - left + 1 < shortest:
                    shortest = right - left + 1
                    #luu lai index  de sau nay write
                    best_left = left
                    best_right = right
                #giam count neu left la nguyen to
                if nt(a[left]):
                    count -= 1
                
                left += 1
    if shortest == float('inf'):
        fo.write(str(-1))
    fo.write(str(a[best_left:best_right+1]))


main()
fi.close()
fo.close()