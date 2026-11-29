s = 'hhhohooohohohoooooccccccccsssssssssiinnnnnhhhh'
dup_text = []
for c in s:
    if not dup_text or c!=dup_text[-1]:
        dup_text.append(c)
        print(dup_text)
print(''.join(dup_text))`