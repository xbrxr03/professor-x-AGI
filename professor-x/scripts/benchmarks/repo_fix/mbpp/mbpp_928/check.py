import sys
from solution import *
try:
    assert change_date_format('2026-01-02')=='02-01-2026'
    assert change_date_format('2021-01-04')=='04-01-2021'
    assert change_date_format('2030-06-06')=='06-06-2030'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
