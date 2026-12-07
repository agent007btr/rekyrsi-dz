def count_numbers(data):
    total = 0
    for it in data:
        if type(it) == list:
            total = total + count_numbers(it)
        else:
            total = total + 1
    return total
print(count_numbers([2, [5, 7], [], [9, [1, 3]]]))
print(count_numbers([]))
print(count_numbers([[], [[]]]))
print(count_numbers([1, [2, [3]], 4]))