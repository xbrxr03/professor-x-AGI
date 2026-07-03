import sys
from solution import *
try:
    assert rearange_string("aab")==('aba')
    assert rearange_string("aabb")==('abab')
    assert rearange_string("abccdd")==('cdabcd')
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
