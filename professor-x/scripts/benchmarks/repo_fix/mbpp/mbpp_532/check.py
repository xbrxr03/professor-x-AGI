import sys
from solution import *
try:
    assert check_permutation("abc", "cba") == True
    assert check_permutation("test", "ttew") == False
    assert check_permutation("xxyz", "yxzx") == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
