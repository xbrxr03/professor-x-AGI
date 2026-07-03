import sys
from solution import *
try:
    assert sum_difference(12)==5434
    assert sum_difference(20)==41230
    assert sum_difference(54)==2151270
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
