def tri_recursion(k):
    if (k > 0):
        result = k + tri_recursion(k - 1)
        print(result)
    else:
        result = 0
    return result


print("\n\nRecursion Example Results")
tri_recursion(6)

# 6 + f(5) = 6 + 15 = 21
# 5 + f(4) = 5 + 10 = 15
# 4 + f(3) = 4 + 6 = 10
# 3 + f(2) = 3 + 3 = 6
# 2 + f(1) = 2 + 1 = 3
# 1 + f(0) = 1 + 0 = 1
