import sys
from solution import *
try:
    assert count_elim([10,20,30,(10,20),40])==3
    assert count_elim([10,(20,30),(10,20),40])==1
    assert count_elim([(10,(20,30,(10,20),40))])==0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
