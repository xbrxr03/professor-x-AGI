import sys
from solution import *
try:
    assert min_sum_path([[ 2 ], [3, 9 ], [1, 6, 7 ]]) == 6
    assert min_sum_path([[ 2 ], [3, 7 ], [8, 5, 6 ]]) == 10 
    assert min_sum_path([[ 3 ], [6, 4 ], [5, 2, 7 ]]) == 9
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
