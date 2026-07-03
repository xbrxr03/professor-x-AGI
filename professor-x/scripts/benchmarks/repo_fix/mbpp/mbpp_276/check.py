import sys
from solution import *
try:
    assert volume_cylinder(10,5)==1570.7500000000002
    assert volume_cylinder(4,5)==251.32000000000002
    assert volume_cylinder(4,10)==502.64000000000004
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
