import sys
from solution import *
try:
    assert min_length([[0], [1, 3], [5, 7], [9, 11], [13, 15, 17]])==(1, [0])
    assert min_length([[1], [5, 7], [10, 12, 14,15]])==(1, [1])
    assert min_length([[5], [15,20,25]])==(1, [5])
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
