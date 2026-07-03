import sys
from solution import *
try:
    assert area_polygon(4,20)==400.00000000000006
    assert area_polygon(10,15)==1731.1969896610804
    assert area_polygon(9,7)==302.90938549487214
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
