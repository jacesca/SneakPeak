def uppercase_decorator(function):
    def wrapper():
        result = function()
        make_uppercase = result.upper()
        return make_uppercase

    return wrapper


@uppercase_decorator
def say_hi():
    return 'hello there'


sample = say_hi()
print(sample)
