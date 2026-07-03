import sys
from solution import *
try:
    assert profit_amount(1500,1200)==300
    assert profit_amount(100,200)==None
    assert profit_amount(2000,5000)==None
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
