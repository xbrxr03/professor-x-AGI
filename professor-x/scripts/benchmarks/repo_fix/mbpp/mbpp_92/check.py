import sys
from solution import *
try:
    assert is_undulating("1212121") == True
    assert is_undulating("1991") == False
    assert is_undulating("121") == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
