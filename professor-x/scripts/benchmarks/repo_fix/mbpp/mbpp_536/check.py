import sys
from solution import *
try:
    assert nth_items([1, 2, 3, 4, 5, 6, 7, 8, 9],2)==[1, 3, 5, 7, 9] 
    assert nth_items([10,15,19,17,16,18],3)==[10,17] 
    assert nth_items([14,16,19,15,17],4)==[14,17]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
