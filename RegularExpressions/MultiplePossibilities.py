import re

from functools import partial


print = partial(print, end='\n\n')

CRED = '\033[42m'
CEND = '\033[0m'


def send_result(pattern, sentence, f, result):
    print(f"""
    Function: {f}
    Pattern : {pattern}
    Sentence: {sentence}
    Result  : {result}
    """)


if __name__ == '__main__':
    #####################################
    # re.search
    #####################################
    pattern = r'the'
    sentence = 'The dog chased the cat.'
    result = re.search(pattern, sentence)
    send_result(pattern, sentence, 're.search', result)

    #####################################
    # Multiple possibilities
    #####################################
    pattern = r'dog|cat|bird|fish'
    sentence = "James has a cat and a dog. The Dog's name is Ken."
    result = re.findall(pattern, sentence)
    send_result(pattern, sentence, 're.findall', result)

    pattern = r'dog|cat|bird|fish'
    sentence = "James has a cat and a dog. The Dog's name is Ken."
    result = re.findall(pattern, sentence, re.IGNORECASE)
    send_result(pattern, sentence, 're.findall with re.IGNORECASE', result)
