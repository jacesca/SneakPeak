import re

pattern = re.compile(r"[.,]")
sentence = "100,000,000.000"
print(pattern.split(sentence))
