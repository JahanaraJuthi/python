# def add_numbers(*args):
#     print(args)
# add_numbers(1,2,3,4)
def add_numbers(*args):
    print(args)
   
nums = list(map(int, input("Enter numbers separated by space: ").split()))
add_numbers(*nums)