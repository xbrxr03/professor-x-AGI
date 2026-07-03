import sys
from solution import *
try:
    assert length_Of_Last_Word("python language") == 8
    assert length_Of_Last_Word("PHP") == 3
    assert length_Of_Last_Word("") == 0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
