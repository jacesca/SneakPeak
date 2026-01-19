import re


pattern = re.compile(r'(?=[^aeiouAEIOU]([aeiouAEIOU]{2,})[^aeiouAEIOU])')
sentences = [
    'rabcdeefgyYhFjkIoomnpOeorteeeeet',
    'match a single character not present in the list below',
    'abaabaabaabaae',
]

for sentence in sentences:
    result = pattern.findall(sentence)
    print(f'Sentence: {sentence}')
    if result:
        print(*result, sep='\n')
    else:
        print(-1)
