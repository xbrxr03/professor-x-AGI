import sys
from solution import *
try:
    assert count_odd([1, 2, 3, 5, 7, 8, 10])==4
    assert count_odd([10,15,14,13,-18,12,-20])==2
    assert count_odd([1, 2, 4, 8, 9])==2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
