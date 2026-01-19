""""
Source: https://developers.google.com/edu/python/regular-expressions
"""  # noqa
import re


############################################
# The search proceeds through the string from start to end,
# stopping at the first match found
############################################
str = 'an example word:cat!!'
match = re.search(r'word:\w\w\w', str)

# If-statement after search() tests if it succeeded
if match:
    print('found', match.group())  # 'found word:cat'
else:
    print('did not find')


# Search for pattern 'iii' in string 'piiig'.
# All of the pattern must match, but it may appear anywhere.
# On success, match.group() is matched text.
match = re.search(r'iii', 'piiig')          # found, match.group() == "iii"
print(match.group())
match = re.search(r'igs', 'piiig')          # not found, match == None
print(match)

# . = any char but \n
match = re.search(r'..g', 'piiig')          # found, match.group() == "iig"

# \d = digit char, \w = word char
match = re.search(r'\d\d\d', 'p123g')       # found, match.group() == "123"
match = re.search(r'\w\w\w', '@@abcd!!')    # found, match.group() == "abc"

# ^ = matches the start of string, so this fails:
match = re.search(r'^b\w+', 'foobar')       # not found, match == None
print(match)
# but without the ^ it succeeds:
match = re.search(r'b\w+', 'foobar')        # found, match.group() == "bar"
print(match.group())

str = 'purple alice-b@google.com monkey dishwasher'
match = re.search(r'\w+@\w+', str)
if match:
    print(match.group())                    # 'b@google'
match = re.search(r'[\w.-]+@[\w.-]+', str)
if match:
    print(match.group())                    # 'alice-b@google.com'
match = re.search(r'([\w.-]+)@([\w.-]+)', str)
if match:
    print(match.group())                    # 'alice-b@google.com'(whole match)
    print(match.group(1))                   # 'alice-b' (the username, group 1)
    print(match.group(2))                   # 'google.com' (the host, group 2)

############################################
# findall() finds *all* the matches and returns
# them as a list of strings, with each string
# representing one match.
############################################
# Suppose we have a text with many email addresses
str = 'purple alice@google.com, blah monkey bob@abc.com blah dishwasher'

# Here re.findall() returns a list of all the found email strings
emails = re.findall(r'[\w\.-]+@[\w\.-]+', str)
print(emails)                             # ['alice@google.com','bob@abc.com']


# findall With Files
# Open file
f = open('RegularExpressions/requirements.txt', 'r', encoding='utf-16')
# Feed the file text into findall(); it returns a list of all the found strings
text = f.read()
# Close file
f.close()
strings = re.findall(r'anaconda[\w\-\.]*', text)  # Find p.e. anaconda-anon-usage  # noqa
print(strings)
strings = re.findall(r'anaconda.*', text)  # Find p.e. anaconda-anon-usage=0.4.3=py311hfc23b7f_100)  # noqa
print(strings)

#################################################
# findall and Groups
#################################################
str = 'purple alice@google.com, blah monkey bob@abc.com blah dishwasher'
tuples = re.findall(r'([\w\.-]+)@([\w\.-]+)', str)
print(tuples)             # [('alice', 'google.com'), ('bob', 'abc.com')]

#################################################
# Greedy vs. Non-Greedy
#################################################
str = '<b>foo</b>'
result = re.search(r'(<.*>)', str)
print(result.group())             # <b>foo</b>
print(re.findall(r'(<.*>)', str))
result = re.search(r'(<.*?>)', str)
print(result.group())             # <b>
print(re.findall(r'(<.*?>)', str))

##################################################
# Substitution (optional)
# The re.sub(pat, replacement, str) function searches
# for all the instances of pattern in the given string,
# and replaces them. The replacement string can include
# '\1', '\2' which refer to the text from group(1),
# group(2), and so on from the original matching text.
##################################################
str = 'purple alice@google.com, blah monkey bob@abc.com blah dishwasher'
# re.sub(pat, replacement, str) -- returns new string with all replacements,
# \1 is group(1), \2 group(2) in the replacement
print(re.sub(r'([\w\.-]+)@([\w\.-]+)', r'\1@yo-yo-dyne.com', str))
# purple alice@yo-yo-dyne.com, blah monkey bob@yo-yo-dyne.com blah dishwasher
