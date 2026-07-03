import sys
from solution import *
try:
    assert lower_ctr('abc') == 3
    assert lower_ctr('string') == 6
    assert lower_ctr('Python') == 5
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
