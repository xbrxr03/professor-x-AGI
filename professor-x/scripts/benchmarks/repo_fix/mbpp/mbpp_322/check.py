import sys
from solution import *
try:
    assert position_min([12,33,23,10,67,89,45,667,23,12,11,10,54])==[3,11]
    assert position_min([1,2,2,2,4,4,4,5,5,5,5])==[0]
    assert position_min([2,1,5,6,8,3,4,9,10,11,8,12])==[1]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
