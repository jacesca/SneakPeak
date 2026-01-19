def a_decorator_general_function(function):
    def wrapper(*args, **kwargs):
        print('The positional arguments are', args)
        print('The keyword arguments are', kwargs)
        function(*args, **kwargs)
    return wrapper


@a_decorator_general_function
def function_with_no_argument():
    print("NO ARGUMENTS HERE!")


print('----------------------------------------------------------')
function_with_no_argument()
print('----------------------------------------------------------')


@a_decorator_general_function
def function_with_arguments(a, b, c):
    print(a, b, c)


function_with_arguments(1, 2, 3)
print('----------------------------------------------------------')


@a_decorator_general_function
def function_with_keyword_arguments(first_name="Derrick", last_name="Mwiti"):
    print("This has shown keyword arguments")


print('Default variables are not passed')
function_with_keyword_arguments()
print('----------------------------------------------------------')
function_with_keyword_arguments(first_name="Anne", last_name="Ritz")
print('----------------------------------------------------------')
