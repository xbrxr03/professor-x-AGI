import sys
from solution import *
try:
    assert len_complex(3,4)==5.0
    assert len_complex(9,10)==13.45362404707371
    assert len_complex(7,9)==11.40175425099138
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
