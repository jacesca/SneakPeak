# numbers = [i+1 for i in range(5)]
# cases = 0
# for i in numbers:
#     print('Max:', i**2)
#     for j in numbers[:i]:
#         print('j:', j)
#         for k in numbers[:i]:
#             if j!=k:
#                 print(f'{j**2} + {k**2}', j**2 + k**2)
#                 if j**2 + k**2 == i**2:
#                     cases += 1


# cases2 = [
#     (j, k, i) 
#     for i in numbers 
#     for j in numbers[:i] 
#     for k in numbers[:i]
#     if (j!=k) and (j**2 + k**2 == i**2)
# ]
# print(cases)
# print(len(cases2))

n = 18
numbers = list(range(1, n+1))
print(numbers)

r = []
for i in numbers:
    for j in numbers[i:]:
        if i + j == n:
            prime_i = [1 for i_s in range(2, i) if i%i_s == 0]
            prime_j = [1 for j_s in range(2, j) if j%j_s == 0]
            # print(i, prime_i)
            # print(j, prime_j)
            if len(prime_i) == 0  and len(prime_j)==0:
                print(i, j)
