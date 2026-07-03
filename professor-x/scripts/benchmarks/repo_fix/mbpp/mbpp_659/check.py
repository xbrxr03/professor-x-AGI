import sys
from solution import *
try:
    assert Repeat([10, 20, 30, 20, 20, 30, 40, 50, -20, 60, 60, -20, -20]) == [20, 30, -20, 60]
    assert Repeat([-1, 1, -1, 8]) == [-1]
    assert Repeat([1, 2, 3, 1, 2,]) == [1, 2]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
