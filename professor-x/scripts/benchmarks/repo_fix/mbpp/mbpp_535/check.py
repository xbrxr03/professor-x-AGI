import sys
from solution import *
try:
    assert topbottom_surfacearea(10)==314.15000000000003
    assert topbottom_surfacearea(5)==78.53750000000001
    assert topbottom_surfacearea(4)==50.264
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
