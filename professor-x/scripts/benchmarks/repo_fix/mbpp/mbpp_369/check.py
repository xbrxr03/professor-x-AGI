import sys
from solution import *
try:
    assert lateralsurface_cuboid(8,5,6)==156
    assert lateralsurface_cuboid(7,9,10)==320
    assert lateralsurface_cuboid(10,20,30)==1800
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
