import sys
from solution import *
try:
    assert end_num('abcdef')==False
    assert end_num('abcdef7')==True
    assert end_num('abc')==False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
