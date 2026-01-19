def uppercase_decorator(function):
    def wrapper():
        func = function()
        make_uppercase = func.upper()
        return make_uppercase

    return wrapper


# Explicit method
def say_hi():
    return 'hello there'


decorate = uppercase_decorator(say_hi)
result = decorate()
print(result)


# Decorator method (implicit)
@uppercase_decorator
def say_hi():
    return 'hello there'


result = say_hi()
print(result)
