import sys
from solution import *
try:
    assert sqrt_root(4)==2
    assert sqrt_root(16)==4
    assert sqrt_root(400)==20
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
