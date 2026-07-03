import sys
from solution import *
try:
    assert arc_length(9,45)==3.5357142857142856
    assert arc_length(9,480)==None
    assert arc_length(5,270)==11.785714285714285
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
