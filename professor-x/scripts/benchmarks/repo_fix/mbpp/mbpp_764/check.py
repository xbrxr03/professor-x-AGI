import sys
from solution import *
try:
    assert number_ctr('program2bedone') == 1
    assert number_ctr('3wonders') ==1
    assert number_ctr('123') == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
