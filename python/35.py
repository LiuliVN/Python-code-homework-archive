fi = open('doanhthu.inp','r')
fo = open('doanhthu.out','w')
x,y,d,m = map(int,fi.readline().split())
thang = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
tong_so_ngay = sum(thang[:m-1])
so_tuan = tong_so_ngay // 7 
so_ngay_thg = so_tuan * 5 + 1
so_ngay_db = so_tuan * 2
kq = 3 + (so_ngay_db * 3) + (so_ngay_thg*2)
fo.write(str(kq))
fi.close()
fo.close()
