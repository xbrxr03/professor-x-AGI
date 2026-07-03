import sys
from solution import *
try:
    assert are_Rotations("abc","cba") == False
    assert are_Rotations("abcd","cdba") == False
    assert are_Rotations("abacd","cdaba") == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
