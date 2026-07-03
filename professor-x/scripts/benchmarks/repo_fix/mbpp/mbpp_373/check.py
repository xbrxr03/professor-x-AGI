import sys
from solution import *
try:
    assert volume_cuboid(1,2,3)==6
    assert volume_cuboid(5,7,9)==315
    assert volume_cuboid(10,15,21)==3150
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
