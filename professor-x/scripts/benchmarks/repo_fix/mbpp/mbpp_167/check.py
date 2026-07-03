import sys
from solution import *
try:
    assert next_Power_Of_2(0) == 1
    assert next_Power_Of_2(5) == 8
    assert next_Power_Of_2(17) == 32
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
