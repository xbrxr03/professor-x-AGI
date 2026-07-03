import sys
from solution import *
try:
    assert cal_electbill(75)==246.25
    assert cal_electbill(265)==1442.75
    assert cal_electbill(100)==327.5
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
