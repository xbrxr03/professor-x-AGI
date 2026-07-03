import sys
from solution import *
try:
    assert Seq_Linear([0,2,4,6,8,10]) == "Linear Sequence"
    assert Seq_Linear([1,2,3]) == "Linear Sequence"
    assert Seq_Linear([1,5,2]) == "Non Linear Sequence"
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
