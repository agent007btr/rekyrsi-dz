def count_digit(number, digit):
    if number < 10:
        if number == digit:
            return 1
        else:
            return 0
    else:
        last_digit = number % 10
    count = count_digit(number // 10, digit)
    if last_digit == digit:
            return count + 1
    else:
            return count
print(count_digit(707170, 7))
print(count_digit(12121, 1))
print(count_digit(0, 0))
print(count_digit(1234, 9))