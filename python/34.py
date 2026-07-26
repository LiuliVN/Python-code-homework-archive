fi = open('dihoc.inp','r')
fo = open('dihoc.out','w')
a,b,x,y = map(int,fi.readline().split())
t_s_nam = int(a/x) * 3600
t_s_an = int(b/y) * 3600
bd = 6*3600
tg_namdentruong = bd + t_s_nam
tg_andentruong = bd + t_s_an
print(tg_andentruong,tg_namdentruong)
chenh_lech = abs(tg_namdentruong-tg_andentruong)
print(chenh_lech)


h_cl = (chenh_lech // 3600)%24
m_cl = (chenh_lech // 60) % 60
s_cl = chenh_lech % 60
fo.write(f"{h_cl} {m_cl} {s_cl}")
fi.close()
fo.close()