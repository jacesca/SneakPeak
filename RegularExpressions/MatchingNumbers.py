"""
A valid mobile number is a ten digit number starting with a  or .
https://www.hackerrank.com/challenges/validating-the-phone-number/submissions/code/381827934
"""
import re


pattern = re.compile("^[789][0-9]{9}$")
# pattern = re.compile("^[789]\d{9}$")  # noqa

# n = int(input().strip())
# for _ in range(n):
#     if pattern.match(input().strip()):
#         print('YES')
#     else:
#         print('NO')
numbers = ['9587456281', '1252478965', '87456985211']
#           YES             NO              NO
for n in numbers:
    if pattern.match(n):
        print('YES')
    else:
        print('NO')
