import sys
from solution import *
try:
    assert smallest_multiple(13)==360360
    assert smallest_multiple(2)==2
    assert smallest_multiple(1)==1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
