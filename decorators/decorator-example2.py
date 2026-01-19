# Using functools.wraps we do not lost the doc of the original function
from functools import wraps


def my_decorator(f):
    @wraps(f)
    def wrapper(*args, **kwds):
        print('Calling decorated function')
        return f(*args, **kwds)
    return wrapper


@my_decorator
def example():
    """Docstring of example"""
    print('Called example function')


print('-------------------------------------------')
example()
print(example.__name__)
print(example.__doc__)
print('-------------------------------------------')


# If we do not use functools.wrap we lost the documentation of the
# original function. The information will correspond to the decorater
def my_decorator2(f):
    def wrapper(*args, **kwds):
        print('Calling decorated function')
        return f(*args, **kwds)
    return wrapper


@my_decorator2
def example():
    """Docstring of example"""
    print('Called example function')


print('-------------------------------------------')
example()
print(example.__name__)
print(example.__doc__)
print('-------------------------------------------')
