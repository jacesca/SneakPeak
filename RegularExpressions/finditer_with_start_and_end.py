"""
Find the indices of the start and end of string  in .
"""
import re


sentences = [
    ('a1234', '1234'),
    ('aaadaa', 'aa'),
    ('aaadaa', 'ad'),
    ('jjhv', 'z')
]

for sentence, key in sentences:
    pattern = re.compile(fr'(?=({key}))')
    result = list(map(lambda x: f'({x.start(1)}, {x.end(1)-1})', pattern.finditer(sentence)))  # noqa

    print(f'Sentence: {sentence}')
    print(f'Pattern: {pattern}')
    if result:
        print(*result, sep='\n')    # noqa
        print(list(map(lambda x: x.group(1), pattern.finditer(sentence))))  # noqa
        print(pattern.findall(sentence), end='\n\n')
    else:
        print('(-1, -1)')
