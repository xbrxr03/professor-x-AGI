import sys
from solution import *
try:
    assert surfacearea_cone(5,12)==282.7433388230814
    assert surfacearea_cone(10,15)==880.5179353159282
    assert surfacearea_cone(19,17)==2655.923961165254
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
