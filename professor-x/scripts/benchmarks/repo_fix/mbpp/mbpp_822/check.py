import sys
from solution import *
try:
    assert pass_validity("password")==False
    assert pass_validity("Password@10")==True
    assert pass_validity("password@10")==False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
