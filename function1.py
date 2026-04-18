def sum_func(a, b):
    return a + b
def sub_func(a, b):
    return a - b
def mul_func(a, b):
    return a * b
def div_func(a, b):
    return a / b
def mod_func(a, b):
    return a % b
n1 = int(input("Enter number 1: "))
n2 = int(input("Enter number 2: "))
print("SUM =", sum_func(n1, n2))
print("SUB =", sub_func(n1, n2))
print("MULTIPLICATION =", mul_func(n1, n2))
print("DIVISION =", div_func(n1, n2))
print("MOD =", mod_func(n1, n2))