def sum_all(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total
nums = list(map(int, input("Enter number separated by space: ").split()))
print(sum_all(*nums))
print(sum_all(1, 2, 3, 4))