import sys
from solution import *
try:
    assert area_pentagon(5)==43.01193501472417
    assert area_pentagon(10)==172.0477400588967
    assert area_pentagon(15)==387.10741513251753
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
