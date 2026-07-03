import sys
from solution import *
try:
    assert babylonian_squareroot(10)==3.162277660168379
    assert babylonian_squareroot(2)==1.414213562373095
    assert babylonian_squareroot(9)==3.0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
