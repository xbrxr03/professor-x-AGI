import sys
from solution import *
try:
    assert split_lowerstring("AbCd")==['bC','d']
    assert split_lowerstring("Python")==['y', 't', 'h', 'o', 'n']
    assert split_lowerstring("Programming")==['r', 'o', 'g', 'r', 'a', 'm', 'm', 'i', 'n', 'g']
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
