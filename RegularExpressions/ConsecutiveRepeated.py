"""
Example code to ilustrate match.
The match() function only checks if the RE matches at the beginning
of the string
https://www.hackerrank.com/challenges/re-group-groups/submissions/code/381346493
"""
import re


CRED = '\033[42m'
CEND = '\033[0m'


#  Find the first occurrence of an alphanumeric character in (read from left
# to right) that has consecutive repetitions.
pattern = re.compile(r'([a-zA-Z0-9])\1')
sentences = [
    '..01234567891111213330144151617182212223',
    '__commit__',
    '__init__'
]

print(CRED + 'First consecutive repeated occurrence with search' + CEND)
for sentence in sentences:
    m = pattern.search(sentence)
    print('Sentence: ', sentence)
    print(m.group(1) if m else '-1')
    print(m.groups() if m else 'No groups')
    print(set(pattern.findall(sentence)), '\n')
