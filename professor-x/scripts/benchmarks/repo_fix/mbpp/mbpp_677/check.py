import sys
from solution import *
try:
    assert validity_triangle(60,50,90)==False
    assert validity_triangle(45,75,60)==True
    assert validity_triangle(30,50,100)==True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
