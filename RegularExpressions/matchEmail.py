"""
A valid email address meets the following criteria:
- It's composed of a username, domain name, and extension assembled
  in this format: username@domain.extension
- The username starts with an English alphabetical character, and any
  subsequent characters consist of one or more of the following:
  alphanumeric characters, -,., and _.
- The domain and extension contain only English alphabetical characters.
- The extension is , , or  characters in length.
https://www.hackerrank.com/challenges/validating-named-email-addresses/submissions/code/381833845
"""
import email.utils
import re


pattern = re.compile('^[a-z][a-z0-9-_.]+@[a-z]+[.][a-z]{1,3}$', re.IGNORECASE)
list_of_mails = [
    'DEXTER <dexter@hotmail.com>',      # Valid
    'VIRUS <virus!@variable.:p>',
    'dheeraj <dheeraj-234@gmail.com>',  # Valid
    'crap <itsallcrap>',
    'harsh <harsh_1234@rediff.in>',     # Valid
    'kumal <kunal_shin@iop.az>',        # Valid
    'mattp <matt23@@india.in>',
    'harsh <.harsh_1234@rediff.in>',
    'harsh <-harsh_1234@rediff.in>',
    'vin <vineet@>',
    'vineet <vineet@gmail.com>',        # Valid
    'vineet <vineet@gma.il.co.m>',
    'vineet <vineet@gma-il.co-m>',
    'vineet <vineet@gma,il.co@m>',
    'vineet <vineet@gmail,com>',
    'vineet <.vin@gmail.com>',
    'vineet <vin-nii@gmail.com>',       # Valid
    'vineet <v__i_n-n_ii@gmail.com>',   # Valid
]
for name_mail in list_of_mails:
    _, mail = email.utils.parseaddr(name_mail)
    if pattern.match(mail):
        print(name_mail)
