import sys
from solution import *
try:
    assert subset([1, 2, 3, 4],4) == 1
    assert subset([5, 6, 9, 3, 4, 3, 4],7) == 2
    assert subset([1, 2, 3 ],3) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
