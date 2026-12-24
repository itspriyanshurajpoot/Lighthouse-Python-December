# Closure
def outer_function():
    print("I am outer function")

    def inner_function():
        print("I am inner function")

    return inner_function



# inner = outer_function()
# inner()

def power(base):
    def expo(exponent):
        return base ** exponent

    return expo

expo1 = power(2) # base 2
expo2 = power(3) # base 3

value = expo1(3) # 8
value2 = expo2(3) # 27

print(value, value2)


def displayName(name):
    def inner():
        return name

    return inner

inner1 = displayName("ABC")
name = inner1()
print(name)


# Lambda
def sum(a, b):
    return a + b

value = sum(1, 2)
print(value) # 3

sum = lambda a, b : a + b
value = sum(1, 2)
print(value) # 3