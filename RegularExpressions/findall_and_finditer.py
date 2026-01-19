import re
from functools import partial


print = partial(print, end='\n\n')

pattern = r'\w'
sentence = 'http://www.hackerrank.com/'
print(sentence)

# re.findall()
# The expression re.findall() returns all the non-overlapping matches of
# patterns in a string as a list of strings.
result = re.findall(pattern, sentence)
print(result)

# re.finditer()
# The expression re.finditer() returns an iterator yielding MatchObject
# instances over all non-overlapping matches for the re pattern in the
# string.
result = re.finditer(pattern, sentence)
print(result)
print(list(result))
print(list(map(lambda x: x.group(), re.finditer(pattern, sentence))))
