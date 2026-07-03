import sys
from solution import *
try:
    assert nth_super_ugly_number(12,[2,7,13,19])==32
    assert nth_super_ugly_number(10,[2,7,13,19])==26
    assert nth_super_ugly_number(100,[2,7,13,19])==5408
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
