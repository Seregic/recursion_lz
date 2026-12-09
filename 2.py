def convert_to_base(n, b):
    #проверка диапозона
    if b < 2 or b > 16:
        return 0
    d = "0123456789ABCDEF"
    #обработка отрицательных чисел
    if n < 0:
        return "-" + convert_to_base(-n, b)
    #если число меньше основания
    if n < b:
        return d[n]
    #рекурсия
    return convert_to_base(n // b, b) + d[n % b]
print(convert_to_base(255, 16))  
print(convert_to_base(255, 2))  