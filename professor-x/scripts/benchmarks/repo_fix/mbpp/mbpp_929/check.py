import sys
from solution import *
try:
    assert count_tuplex((2, 4, 5, 6, 2, 3, 4, 4, 7),4)==3
    assert count_tuplex((2, 4, 5, 6, 2, 3, 4, 4, 7),2)==2
    assert count_tuplex((2, 4, 7, 7, 7, 3, 4, 4, 7),7)==4
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
