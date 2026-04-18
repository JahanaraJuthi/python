x ="global"
# print(x)
def outer():
    x="enclosing"
    # print(x)
    def inner():
        x="local"
        print(x)
    inner()
outer()
# print(x)