"""
Detect Floating Point Number
Rules:
- Number can start with +, - or . symbol.
- Number must contain at least 1 decimal value.
  p.e. 100. is False, and 100.0 is True.
- Number must have exactly one . symbol.
- Number must not give any exceptions when converted using float(N).
"""
# import os
import re

from functools import partial


print = partial(print, end='\n\n')


def isFloatNumber(val):
    # pattern = re.compile(r'^([+-]?\d*[.]{1}\d+)$')  # or
    pattern = re.compile(r'^([+-]?\d*\.\d+)$')
    if pattern.match(val):
        return 'True'
    else:
        return 'False'


if __name__ == '__main__':
    numbers = [
        '4.0a0', '-1.00', '+4.54', 'SomeRandomStuff', '+hola',
        '9..0', '10.', '1.414', '+-1.5486468', '.+0',
        '1+1.0', 'a.a1', '0.5.0', '+.5486468', '0', '0.5.0',
    ]
    for n in numbers:
        print(f'"{n}": {isFloatNumber(n)}')

    # # Next code is to print in stdout
    # n = int(input().rstrip())
    # fptr = open(os.environ['OUTPUT_PATH'], 'w')
    # for _ in range(n):
    #     val = input().strip()
    #     result = isFloat(val)
    #     fptr.write(result)
    #     fptr.write('\n')
