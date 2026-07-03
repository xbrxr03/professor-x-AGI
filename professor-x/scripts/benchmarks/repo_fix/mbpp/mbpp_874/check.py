import sys
from solution import *
try:
    assert check_Concat("abcabcabc","abc") == True
    assert check_Concat("abcab","abc") == False
    assert check_Concat("aba","ab") == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
