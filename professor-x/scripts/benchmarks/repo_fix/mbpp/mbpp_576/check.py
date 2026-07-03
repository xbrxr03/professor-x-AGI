import sys
from solution import *
try:
    assert is_Sub_Array([1,4,3,5],[1,2],4,2) == False
    assert is_Sub_Array([1,2,1],[1,2,1],3,3) == True
    assert is_Sub_Array([1,0,2,2],[2,2,0],4,3) ==False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
