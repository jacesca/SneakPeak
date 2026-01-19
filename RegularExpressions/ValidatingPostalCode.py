import re


regex_integer_in_range = r"^[1-9]\d{5}$"  # Do not delete 'r'.
regex_alternating_repetitive_digit_pair = r"(\d)\d\1"  # Do not delete 'r'.
what_return_this = r"(?=(\d)\d\1)"
############################################
# As we are working with "findall" method, we need to remember
# that this method only returns all non-overlapping matches.
# That why the first pattern "regex_alternating_repetitive_digit_pair"
# will not return all possible cases.
# However "what_return_this" doesn’t consume any of the string, 
# overlapping is allowed and all cases will be visible.
############################################

P = [
    '110000',   # Not Valid
    '121426',   # Not Valid
    '523563',   # Valid
    '552523',   # Not Valid
    '4542867',  # Not Valid
    '999999',   # Not Valid
]

for p in P:
    correct_range = bool(re.match(regex_integer_in_range, p))
    alt_repet_num = re.findall(
        regex_alternating_repetitive_digit_pair, p)
    print(f"""
        {p} > {
            'Valid'
            if correct_range and not alt_repet_num else
            'Not Valid'
        }
        Between 100000 and 999999: {correct_range}
        Exist alternative repetitive number: {alt_repet_num}
        {re.findall(what_return_this, p)}
    """)
