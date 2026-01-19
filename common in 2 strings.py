# Find the common sequence between two strings: 
# String str1 = "iloveqaautomationtesting"; 
# String str2 =   "doingautomationcodechallengeti"; 
# Common Sequence: automation

def longest_common_substring(str1, str2):
    # Create a matrix to store lengths of longest common suffixes of substrings.
    # Initialize the matrix with zeros.
    matrix = [[0] * (len(str2) + 1) for _ in range(len(str1) + 1)]
    print(matrix)

    # Variable to store the length of the longest common substring.
    longest_length = 0
    # Variable to store the ending index of the longest common substring in str1.
    end_idx_str1 = 0
    
    # Build the matrix.
    for i in range(1, len(str1) + 1):
        for j in range(1, len(str2) + 1):
            # If characters match, update the matrix.
            if str1[i - 1] == str2[j - 1]:
                matrix[i][j] = matrix[i - 1][j - 1] + 1
                # Update longest_length and end_idx_str1 if a longer common substring is found.
                if matrix[i][j] > longest_length:
                    longest_length = matrix[i][j]
                    end_idx_str1 = i
            else:
                matrix[i][j] = 0
    
    print(matrix)
    # Extract the longest common substring from str1.
    common_sequence = str1[end_idx_str1 - longest_length:end_idx_str1]
    
    return common_sequence

# Test the function
str1 = "iloveqaautomationtesting"
str2 = "doingautomationcodechallengeti"
print(longest_common_substring(str1, str2))  # Output: automation
