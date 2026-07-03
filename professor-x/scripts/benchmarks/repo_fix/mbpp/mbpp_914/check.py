import sys
from solution import *
try:
    assert is_Two_Alter("abab") == True
    assert is_Two_Alter("aaaa") == False
    assert is_Two_Alter("xyz") == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
