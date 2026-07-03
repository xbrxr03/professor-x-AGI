import sys
from solution import *
try:
    assert first_repeated_char("abcabc") == "a"
    assert first_repeated_char("abc") == "None"
    assert first_repeated_char("123123") == "1"
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
