# from functools import wraps
import inspect


def my_decorator(f):
    sig = inspect.signature(f)

    # @wraps(f)
    def wrapper(*args, **kwds):
        bound = sig.bind(*args, **kwds)
        bound.apply_defaults()
        print('Calling decorated function')
        print('called with:', bound.arguments)
        return f(*args, **kwds)
    return wrapper


@my_decorator
def example(i, j=0):
    """Docstring"""
    print('Called example function')


example(i=1)
