import sys
from solution import *
try:
    assert filter_evennumbers([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])==[2, 4, 6, 8, 10]
    assert filter_evennumbers([10,20,45,67,84,93])==[10,20,84]
    assert filter_evennumbers([5,7,9,8,6,4,3])==[8,6,4]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
