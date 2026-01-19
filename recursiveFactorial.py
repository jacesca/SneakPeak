def my_factorial(n):
    if n > 1:
        return n * my_factorial(n-1)
    elif n == 1:
        return 1
    else:
        return 0


print(my_factorial(5))

# with lambda
my_fact = lambda n: n * my_fact(n-1) if n > 1 else 1
print(my_fact(5))
