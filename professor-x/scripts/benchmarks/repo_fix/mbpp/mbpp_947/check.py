import sys
from solution import *
try:
    assert len_log(["win","lose","great"]) == 3
    assert len_log(["a","ab","abc"]) == 1
    assert len_log(["12","12","1234"]) == 2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
