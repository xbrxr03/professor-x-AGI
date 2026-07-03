import sys
from solution import *
try:
    assert left_rotate("python",2) == "thonpy"   
    assert left_rotate("bigdata",3 ) == "databig" 
    assert left_rotate("hadoop",1 ) == "adooph" 
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
