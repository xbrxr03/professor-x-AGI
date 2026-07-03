import sys
from solution import *
try:
    assert previous_palindrome(99)==88
    assert previous_palindrome(1221)==1111
    assert previous_palindrome(120)==111
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
