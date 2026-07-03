import sys
from solution import *
try:
    assert tn_ap(1,5,2)==9
    assert tn_ap(2,6,4)==22
    assert tn_ap(1,4,5)==16
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
