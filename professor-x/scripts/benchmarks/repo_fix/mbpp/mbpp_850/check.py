import sys
from solution import *
try:
    assert is_triangleexists(50,60,70)==True
    assert is_triangleexists(90,45,45)==True
    assert is_triangleexists(150,30,70)==False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
