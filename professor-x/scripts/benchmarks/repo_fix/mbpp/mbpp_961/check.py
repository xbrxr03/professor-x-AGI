import sys
from solution import *
try:
    assert roman_to_int('MMMCMLXXXVI')==3986
    assert roman_to_int('MMMM')==4000
    assert roman_to_int('C')==100
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
