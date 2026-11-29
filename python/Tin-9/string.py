x = 'ab123abcba57'
y = 'cba12abcbad23'
def sinh(x):
    ans = set(x)
    for i in range(len(x)):
        for j in range(