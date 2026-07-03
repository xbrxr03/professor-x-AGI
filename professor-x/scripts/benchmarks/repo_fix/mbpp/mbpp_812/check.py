import sys
from solution import *
try:
    assert road_rd("ravipadu Road")==('ravipadu Rd.')
    assert road_rd("palnadu Road")==('palnadu Rd.')
    assert road_rd("eshwar enclave Road")==('eshwar enclave Rd.')
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
