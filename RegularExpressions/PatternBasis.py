"""
Regular Expression HOWTO
https://docs.python.org/3/howto/regex.html
"""
import re

from functools import partial


print = partial(print, end='\n\n')


sentence = '\n\nThe cost is: $900.69 dollars per 10 kilograms of it!.'
print(sentence)
pattern_list = [
    r'\d',        # Matches any decimal digit; this is equivalent to the class [0-9].  # noqa
    r'\d+',       # Matches any decimal digit; this is equivalent to the class [0-9].  # noqa
    r'\D+',       # Matches any non-digit character; this is equivalent to the class [^0-9].  # noqa
    r'\w+',       # Matches any alphanumeric character; this is equivalent to the class [a-zA-Z0-9_].  # noqa
    r'\W+',       # Matches any non-alphanumeric character; this is equivalent to the class [^a-zA-Z0-9_].  # noqa
    r'\s+',       # Matches any whitespace character; this is equivalent to the class [ \t\n\r\f\v].  # noqa
    r'\S+',       # Matches any non-whitespace character; this is equivalent to the class [^ \t\n\r\f\v].  # noqa
    r'[\s,.]+'    # Matches any whitespace character, or ',' or '.'.
]
for pattern in pattern_list:
    print(pattern, ': ', re.findall(pattern, sentence))
