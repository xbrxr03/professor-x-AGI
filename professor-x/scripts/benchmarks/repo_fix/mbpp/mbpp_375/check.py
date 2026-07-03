import sys
from solution import *
try:
    assert round_num(4722,10)==4720
    assert round_num(1111,5)==1110
    assert round_num(219,2)==218
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
