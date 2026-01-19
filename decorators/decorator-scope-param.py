def decorator_maker_with_arguments(d_p1, d_p2, d_p3):
    def decorator(func):
        def wrapper(f_p1, f_p2, f_p3):
            print(f'''
            Decorator params: {d_p1}, {d_p2}, {d_p3}
            Function params: {f_p1}, {f_p2}, {f_p3}
            ''')
            return func(f_p1, f_p2, f_p3)
        return wrapper
    return decorator


var_a = 'Pandas'


@decorator_maker_with_arguments(var_a, "Numpy", "Scikit-learn")
def function_with_arguments(f_p1, f_p2, f_p3):
    print(f"The function only knows about its arguments: {f_p1}, {f_p2}, {f_p3}")  # noqa


var_b = "Python"
function_with_arguments(var_b, "Science", "Tools")
