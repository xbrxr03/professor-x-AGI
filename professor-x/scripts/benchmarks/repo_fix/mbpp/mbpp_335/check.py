import sys
from solution import *
try:
    assert ap_sum(1,5,2)==25
    assert ap_sum(2,6,4)==72
    assert ap_sum(1,4,5)==34
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
