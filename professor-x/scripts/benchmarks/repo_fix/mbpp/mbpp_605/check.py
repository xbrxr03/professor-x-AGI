import sys
from solution import *
try:
    assert prime_num(13)==True
    assert prime_num(7)==True
    assert prime_num(-1010)==False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
