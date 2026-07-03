import sys
from solution import *
try:
    assert access_key({'physics': 80, 'math': 90, 'chemistry': 86},0)== 'physics'
    assert access_key({'python':10, 'java': 20, 'C++':30},2)== 'C++'
    assert access_key({'program':15,'computer':45},1)== 'computer'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
