import sys
from solution import *
try:
    assert exchange_elements([0,1,2,3,4,5])==[1, 0, 3, 2, 5, 4] 
    assert exchange_elements([5,6,7,8,9,10])==[6,5,8,7,10,9] 
    assert exchange_elements([25,35,45,55,75,95])==[35,25,55,45,95,75] 
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
