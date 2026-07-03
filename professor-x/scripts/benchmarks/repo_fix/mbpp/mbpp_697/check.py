import sys
from solution import *
try:
    assert count_even([1, 2, 3, 5, 7, 8, 9, 10])==3
    assert count_even([10,15,14,13,-18,12,-20])==5
    assert count_even([1, 2, 4, 8, 9])==3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
