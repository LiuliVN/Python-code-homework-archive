x,y,s = map(int,input().split())
tu_time = (s/x)*3600 +(6*60*60) + (30 * 60)
nam_time = (s/y)*3600+(6*60*60) + (40 * 60)
diff = round(abs(tu_time-nam_time))
gio = diff // 3600
phut = diff // 60 % 60
giay = diff % 60
print(f"{int(gio)}gio: {int(phut)} phut: {int(giay)} giay")