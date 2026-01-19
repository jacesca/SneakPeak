"""
re.sub(pattern, repl, string, count=0, flags=0)
If repl is a function, it is called for every non-overlapping occurrence
of pattern.
"""
import re


CRED = '\033[42m'
CEND = '\033[0m'


# Squaring numbers
def square(match):
    number = int(match.group(0))
    return str(number**2)


print(CRED + 'Squaring Numbers' + CEND)
sentence = "1 2 3 4 5 6 7 8 9"
print(f'Sentence: {sentence}')
print(re.sub(r"\d+", square, sentence), end='\n\n')


# Remove comment
print(CRED + 'Remove comment' + CEND)
sentence = """
<head>
<title>HTML</title>
</head>
<object type="application/x-flash"
  data="your-file.swf"
  width="0" height="0">
  <!-- <param name="movie"  value="your-file.swf" /> -->
  <param name="quality" value="high"/>
</object>
"""
print(re.sub("(<!--.*?-->)", "", sentence), end='\n\n')

# Replacing && by and, || by or
print(CRED + 'Replacing && by and, || by or' + CEND)
sentences = [
    """
    11
    a = 1;
    b = input();

    if a + b > 0 && a - b < 0:
        start()
    elif a*b > 10 || a/b < 1:
        stop()
    print set(list(a)) | set(list(b))
    #Note do not change &&& or ||| or & or |
    #Only change those '&&' which have space on both sides.
    #Only change those '|| which have space on both sides.
    """,
    'x&& &&& && && x || | ||\|| x'  # noqa
]

for sentence in sentences:
    print(re.sub(
        r'((?<=\s)&&(?=\s))|((?<=\s)\|\|(?=\s))',
        lambda x: 'and' if x.group() == '&&' else 'or',
        sentence
    ), end='\n\n')
