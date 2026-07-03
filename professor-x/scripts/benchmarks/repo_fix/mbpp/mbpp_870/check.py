import sys
from solution import *
try:
    assert sum_positivenum([2, 4, -6, -9, 11, -12, 14, -5, 17])==48
    assert sum_positivenum([10,15,-14,13,-18,12,-20])==50
    assert sum_positivenum([19, -65, 57, 39, 152,-639, 121, 44, 90, -190])==522
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
