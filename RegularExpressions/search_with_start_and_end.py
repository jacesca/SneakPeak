"""
start() & end()
These expressions return the indices of the start and end of the substring
matched by the group.
"""
import re


sentence = 'adsfads 1234 dfadf'
pattern = r'\d+'
m = re.search(pattern, sentence)
print(m.start(), m.end())
print(sentence[m.start():m.end()])
