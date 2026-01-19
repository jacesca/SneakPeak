# def longest_common_substring(s1, s2):
#     # Create a matrix to store the length of the longest common suffix for substrings
#     m = len(s1)
#     n = len(s2)
#     lcs_matrix = [[0] * (n + 1) for _ in range(m + 1)]
    
#     longest = 0  # Length of longest common substring
#     lcs_end = 0  # Ending index of the longest common substring in s1
    
#     # Fill the matrix
#     for i in range(1, m + 1):
#         for j in range(1, n + 1):
#             if s1[i - 1] == s2[j - 1]:
#                 lcs_matrix[i][j] = lcs_matrix[i - 1][j - 1] + 1
#                 if lcs_matrix[i][j] > longest:
#                     longest = lcs_matrix[i][j]
#                     lcs_end = i
#             else:
#                 lcs_matrix[i][j] = 0
    
#     # Extract the longest common substring
#     return s1[lcs_end - longest: lcs_end]

# # Example usage
# s1 = "abcdef"
# s2 = "zbcdf"
# common_substring = longest_common_substring(s1, s2)
# print(f"Longest common substring: {common_substring}")

s1 = "abcdef"
s2 = "zbcdf"

# def find_longest_common(a, b):
#     if len(a) > len(b):
#         a, b = b, a

#     for i in range(len(a), 0, -1):
#         for j in range(len(a)-i+1):
#             print(b, a, j, i, a[j:j + i], a[j:j + i] in b)
#             # if a[j:j + i] in b:
#             #     return a[j:j + i]
#     return ''

# result = find_longest_common(s1, s2)
# print(result)


def find_common_string(a, b):
    if len(a) > len(b):
        a, b = b, a

    for i in range(len(a), 0, -1):  # ventana del string
        for j in range(len(a) - i + 1):
            if a[j:i] in b:
                print(a[j:i])
                return


find_common_string(s1, s2)
