def convert_to_base(n, b):
    #Если основание вне диапазона, возвращаем None
    if b < 2 or b > 16:
        return None
    d = "0123456789ABCDEF"
    #Обработка отрицательных чисел
    if n < 0:
        return "-" + convert_to_base(-n, b)
    #число меньше основания
    if n < b:
        return d[n]
    #Рекурсия
    return convert_to_base(n // b, b) + d[n % b]
print(convert_to_base(255, 16))  
print(convert_to_base(255, 2))  