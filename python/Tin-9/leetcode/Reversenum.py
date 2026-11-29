def reverse(x: int) -> int:
    # Lưu lại dấu của số ban đầu
    is_negative = x < 0
    x = abs(x)
    
    reversed_num = 0
    while x > 0:
        digit = x % 10          # Lấy chữ số cuối cùng
        reversed_num = reversed_num * 10 + digit
        x = x // 10             # Bỏ chữ số cuối đi
        
    return -reversed_num if is_negative else reversed_num
print(reverse(-123))