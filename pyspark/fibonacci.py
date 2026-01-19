def FibonacciRecursiveFunction(n: int) -> list:
    # Using recursive lambda function
    fib = lambda n: n if n < 2 else fib(n-1) + fib(n-2)
    return [fib(i) for i in range(n)]


def ExampleAssignmentExpressions(n: int) -> list:
    # Using assignment expressions
    i0, i1 = -1, 1 
    return [i1 := i0 + (i0 := i1) for j in range(n)]
# Details
# when j=0, i1=0, i0=1, list=0
# when j=1, i1=1, i0=0, list=0,1
# when j=2, i1=1, i0=1, list=0,1,1
# when j=3, i1=2, i0=1, list=0,1,1,2
# when j=4, i1=3, i0=2, list=0,1,1,2,3


n = 10
print(FibonacciRecursiveFunction(n))
print(ExampleAssignmentExpressions(n))
print()

n = 1
print(FibonacciRecursiveFunction(n))
print(ExampleAssignmentExpressions(n))
print()
