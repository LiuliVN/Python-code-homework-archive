with open("str.inp","r") as fi:
    s = fi.read()
freq = [0] * 10
for char in s:
    if char.isdigit():
        freq[int(char)] += 1
print(*freq)

