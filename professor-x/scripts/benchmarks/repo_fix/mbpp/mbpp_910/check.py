import sys
from solution import *
try:
    assert check_date(11,11,2002)==True
    assert check_date(13,11,2002)==False
    assert check_date('11','11','2002')==True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
