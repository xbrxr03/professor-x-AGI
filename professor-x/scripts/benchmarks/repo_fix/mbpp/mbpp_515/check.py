import sys
from solution import *
try:
    assert modular_sum([3, 1, 7, 5], 4, 6) == True
    assert modular_sum([1, 7], 2, 5) == False
    assert modular_sum([1, 6], 2, 5) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
