import sys
from solution import *
try:
    assert sum_series(7)==784
    assert sum_series(5)==225
    assert sum_series(15)==14400
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
