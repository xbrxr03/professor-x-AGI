import sys
from solution import *
try:
    assert my_dict({10})==False
    assert my_dict({11})==False
    assert my_dict({})==True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
