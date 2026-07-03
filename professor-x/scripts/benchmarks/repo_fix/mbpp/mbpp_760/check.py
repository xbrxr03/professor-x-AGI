import sys
from solution import *
try:
    assert unique_Element([1,1,1],3) == 'YES'
    assert unique_Element([1,2,1,2],4) == 'NO'
    assert unique_Element([1,2,3,4,5],5) == 'NO'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
