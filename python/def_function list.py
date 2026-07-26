def so_uoc(n):
    t = 0
    for i in range(1,int(n**0.5)+1):
        if n%i == 0:
            if i**2 == n:
                t += 1
            else:
                t += 2
    return t

def pt(n):
    i = 2
    print(n,'=',end=' ')
    if n%i == 0:
        print(i,end=' ')
        while n!= 1:
            if n%i == 0:
                print(i,end=' ')
                n //= i
            if n>1:
                print('*',end=' ')
            else:
                i += 1
n = int(input())
print(so_uoc(n))
pt(n)

max_d = 1
a = 0
for i in range(1,n+1):
    j=i
    t = 0
    while t < n:
        t+= j
        if t == n:
            d = j-i+1
            if d > max_d:
                a = i
            break
def uoc_nt(n):
    print(f"Kết quả phân tích {n} là: ", end="")
    
    # Bước 1: Xử lý riêng số 2 (số nguyên tố chẵn duy nhất)
    while n % 2 == 0:
        print(2, end=" ")
        n = n // 2
    
    # Bước 2: Kiểm tra các số lẻ từ 3 đến căn bậc hai của n
    # Bước nhảy là 2 (3, 5, 7...) để bỏ qua các số chẵn
    for i in range(3, int(n**0.5) + 1, 2):
        while n % i == 0:
            print(i, end=" ")
            n = n // i
            
    # Bước 3: Nếu sau tất cả mà n vẫn > 2, thì n còn lại chính là một số nguyên tố
    if n > 2:
        print(n)

# Chạy thử
n = int(input("Nhập số cần phân tích: "))
phan_tich_thua_so_nguyen_to(n)
