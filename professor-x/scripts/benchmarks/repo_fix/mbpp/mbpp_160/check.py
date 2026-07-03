import sys
from solution import *
try:
    assert solution(2, 3, 7) == ('x = ', 2, ', y = ', 1)
    assert solution(4, 2, 7) == 'No solution'
    assert solution(1, 13, 17) == ('x = ', 4, ', y = ', 1)
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
