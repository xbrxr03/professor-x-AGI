import sys
from solution import *
try:
    assert count_Substring_With_Equal_Ends('aba') == 4
    assert count_Substring_With_Equal_Ends('abcab') == 7
    assert count_Substring_With_Equal_Ends('abc') == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
