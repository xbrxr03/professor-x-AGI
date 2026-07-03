import sys
from solution import *
try:
    assert sum_Pairs([1,8,9,15,16],5) == 74
    assert sum_Pairs([1,2,3,4],4) == 10
    assert sum_Pairs([1,2,3,4,5,7,9,11,14],9) == 188
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
