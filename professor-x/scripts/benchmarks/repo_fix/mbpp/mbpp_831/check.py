import sys
from solution import *
try:
    assert count_Pairs([1,1,1,1],4) == 6
    assert count_Pairs([1,5,1],3) == 1
    assert count_Pairs([3,2,1,7,8,9],6) == 0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
