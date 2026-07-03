import sys
from solution import *
try:
    assert series_sum(6)==91
    assert series_sum(7)==140
    assert series_sum(12)==650
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
