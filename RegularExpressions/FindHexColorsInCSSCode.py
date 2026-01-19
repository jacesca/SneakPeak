"""
Task: Find HEX colors in CSS code.
Specifications of HEX Color Code
■ It must start with a '#' symbol.
■ It can have  or  digits.
■ Each digit is in the range of  to . ( and ).
■  letters can be lower case. ( and  are also valid digits).
"""
import re


# (?im): IGNORECASE, MULTILINE
pattern = re.compile('(?im)(?!^#)(#[0-9a-f]{6}|#[0-9a-f]{3})')

code = """
#BED
{
    color: #FfFdF8; background-color:#aef;
    font-size: 123px;
    background: -webkit-linear-gradient(top, #f9f9f9, #fff);
}
#Cab
{
    background-color: #ABC;
    border: 2px dashed #fff;
}
"""
# Expected result
# #FfFdF8
# #aef
# #f9f9f9
# #fff
# #ABC
# #fff
result = pattern.findall(code)
if result:
    print(*result, sep='\n')

# # If code is provided in the input
# pattern = re.compile('(?!^#)(#[0-9a-f]{6}|#[0-9a-f]{3})', re.I)
# n = int(input().strip())
# for _ in range(n):
#     result = pattern.findall(input().strip())
#     if result:
#         print(*result, sep='\n')
