fi = open('testcase.inp','r')
fo = open('testcase.out','w')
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
# def main(): 
#     s = fi.readline()
#     lib = dict.fromkeys("abcdefghijklmnopqrstuvwxyz", 0)
#     max_cnt = 0
#     max_char = ''
#     for char in s:
#         if char in lib:
#             lib[char] += 1
#     for char,count in lib.items():
#         if count > max_cnt:
#             max_cnt = count
#             max_char = char
#     fo.write(str(max_char)+'\n')
#     print(max_char)
#     num = tach_so(s)
#     print(num)
#     for i in num:
#         fo.write(str(i)+'\n')
#         print(i)
#     fi.close()
#     fo.close()
# main()



