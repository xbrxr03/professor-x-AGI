import sys
from solution import *
try:
    assert dog_age(12)==61
    assert dog_age(15)==73
    assert dog_age(24)==109
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
