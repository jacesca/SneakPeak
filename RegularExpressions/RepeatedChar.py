import re

pattern = re.compile(r'(\w+)(?=.*?\1)')
sentence = '..01234567891111213141516171822123223'
print(pattern.findall(sentence))
