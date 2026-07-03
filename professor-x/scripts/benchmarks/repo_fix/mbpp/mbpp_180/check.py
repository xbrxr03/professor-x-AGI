import sys
from solution import *
try:
    assert distance_lat_long(23.5,67.5,25.5,69.5)==12179.372041317429
    assert distance_lat_long(10.5,20.5,30.5,40.5)==6069.397933300514
    assert distance_lat_long(10,20,30,40)==6783.751974994595
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
