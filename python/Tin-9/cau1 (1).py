from fractions import Fraction
import math
a,b = 10,16
total = 0
for i in range(a,b+1):
    if i % 2 != 0:
        total += i
print(total)
print(Fraction(a,b))
delta = a*a - 4*b
if delta > 0:
    k = math.isqrt((delta))
    if k **  2 == delta:
        print(Fraction(a-k,2),' ',Fraction(a+k,2))
