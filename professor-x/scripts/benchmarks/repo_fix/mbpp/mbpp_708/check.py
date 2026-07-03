import sys
from solution import *
try:
    assert Convert('python program') == ['python','program']
    assert Convert('Data Analysis') ==['Data','Analysis']
    assert Convert('Hadoop Training') == ['Hadoop','Training']
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
