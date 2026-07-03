import sys
from solution import *
try:
    assert max_sub_array_sum([-2, -3, 4, -1, -2, 1, 5, -3],8) == 5
    assert max_sub_array_sum([1, -2, 1, 1, -2, 1],6) == 2
    assert max_sub_array_sum([-1, -2, 3, 4, 5],5) == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
