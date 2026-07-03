import sys
from solution import *
try:
    assert radix_sort([15, 79, 25, 68, 37]) == [15, 25, 37, 68, 79]
    assert radix_sort([9, 11, 8, 7, 3, 2]) == [2, 3, 7, 8, 9, 11]
    assert radix_sort([36, 12, 24, 26, 29]) == [12, 24, 26, 29, 36]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
