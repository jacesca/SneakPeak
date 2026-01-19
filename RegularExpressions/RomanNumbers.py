"""https://www.hackerrank.com/challenges/validate-a-roman-number/problem"""
import re


# PATTERN = re.compile(r'^(M{0,3})(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$')  # noqa
PATTERN = re.compile(r"""
    ^                   # Start
    (M{0,3})            # Thousand
    (CM|CD|D?C{0,3})    # Hundreds
    (XC|XL|L?X{0,3})    # Tens
    (IX|IV|V?I{0,3})    # Units
    $                   # End
""", re.X)


def isRoman(value):
    if PATTERN.match(value):
        return True
    else:
        return False


romans = ['MCMII', 'CDXXI', 'XXXXI', 'VV', 'VVVV', 'VL', 'AEI']
for roman in romans:
    print(roman, isRoman(roman))
