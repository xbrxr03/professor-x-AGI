import sys
from solution import *
try:
    assert min_Jumps(3,4,11)==3.5
    assert min_Jumps(3,4,0)==0
    assert min_Jumps(11,14,11)==1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
