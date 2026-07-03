import sys
from solution import *
try:
    assert remove_Char("aba",'a') == "b"
    assert remove_Char("toggle",'g') == "tole"
    assert remove_Char("aabbc",'b') == "aac"
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
