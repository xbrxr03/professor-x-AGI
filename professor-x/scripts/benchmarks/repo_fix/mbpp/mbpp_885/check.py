import sys
from solution import *
try:
    assert is_Isomorphic("paper","title") == True
    assert is_Isomorphic("ab","ba") == True
    assert is_Isomorphic("ab","aa") == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
