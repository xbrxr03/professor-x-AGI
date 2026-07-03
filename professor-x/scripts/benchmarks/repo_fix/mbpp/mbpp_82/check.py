import sys
from solution import *
try:
    assert volume_sphere(10)==4188.790204786391
    assert volume_sphere(25)==65449.84694978735
    assert volume_sphere(20)==33510.32163829113
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
