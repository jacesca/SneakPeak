"""
Example code to ilustrate match.
The match() function only checks if the RE matches at the beginning
of the string
"""
import re


CRED = '\033[42m'
CEND = '\033[0m'

# group()
#   A group() expression returns one or more subgroups of the match.
email = 'username@hackerrank.com'
print(f'\n\nemail: {email}\n\n')

pattern = r'(\w+)@(\w+)\.(\w+)'
m = re.match(pattern, email)

print(CRED + 're.match(...).group()' + CEND)
print(m.group(0))
print(m.group(1))
print(m.group(2))
print(m.group(3))
print(m.group(1, 2, 3))

# groups()
#   A groups() expression returns a tuple containing all the subgroups of the
#   match.
print(CRED + 're.match(...).groups()' + CEND)
print(m.groups())

# groupdict()
#   A groupdict() expression returns a dictionary containing all the named
#   subgroups of the match, keyed by the subgroup name.
pattern = r'(?P<user>\w+)@(?P<website>\w+)\.(?P<extension>\w+)'
m = re.match(pattern, email)

print(CRED + 're.match(...).groupdict()' + CEND)
print(m.groupdict())
