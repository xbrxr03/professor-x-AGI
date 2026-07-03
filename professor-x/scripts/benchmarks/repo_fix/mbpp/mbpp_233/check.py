import sys
from solution import *
try:
    assert lateralsuface_cylinder(10,5)==314.15000000000003
    assert lateralsuface_cylinder(4,5)==125.66000000000001
    assert lateralsuface_cylinder(4,10)==251.32000000000002
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
