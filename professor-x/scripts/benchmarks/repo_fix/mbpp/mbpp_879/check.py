import sys
from solution import *
try:
    assert text_match("aabbbbd") == 'Not matched!'
    assert text_match("aabAbbbc") == 'Not matched!'
    assert text_match("accddbbjjjb") == 'Found a match!'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
