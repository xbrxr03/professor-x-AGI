import sys
from solution import *
try:
    assert angle_complex(0,1j)==1.5707963267948966 
    assert angle_complex(2,1j)==0.4636476090008061
    assert angle_complex(0,2j)==1.5707963267948966
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
