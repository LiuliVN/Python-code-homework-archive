import math
n,i = map(int,input().split())
a = [map(int,input().split() i for i in range(n): if i <= 10 ** 7


def schph(n):
    count = 0
    for i in range(n):
        if i * i == n:
            count += 1
        else:
            count += 2
