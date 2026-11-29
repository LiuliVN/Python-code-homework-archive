def sum_dgt(n):
    total_sum = 0
    while n > 0:
        total_sum += n % 10
        n //= 10
    return total_sum
def dgt_prodc(n):
    total_prodc = 1
    if n == 0:
        return 0
    else:
        while n > 0:
            total_prodc *= n % 10 
            n //= 10
        return total_prodc
def main():
    n = int(input())
    if n % (sum_dgt(n)+dgt_prodc(n)) == 0:
        print(True)
    else: print(False)
main()