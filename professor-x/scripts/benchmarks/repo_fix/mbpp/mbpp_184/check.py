import sys
from solution import *
try:
    assert greater_specificnum([220, 330, 500],200)==True
    assert greater_specificnum([12, 17, 21],20)==False
    assert greater_specificnum([1,2,3,4],10)==False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
