import sys
from solution import *
try:
    assert convert([1,2,3]) == 123
    assert convert([4,5,6]) == 456
    assert convert([7,8,9]) == 789
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
