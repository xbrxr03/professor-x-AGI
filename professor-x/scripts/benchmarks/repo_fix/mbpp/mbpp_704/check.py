import sys
from solution import *
try:
    assert harmonic_sum(10)==2.9289682539682538
    assert harmonic_sum(4)==2.083333333333333
    assert harmonic_sum(7)==2.5928571428571425 
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
