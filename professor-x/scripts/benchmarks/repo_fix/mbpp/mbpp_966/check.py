import sys
from solution import *
try:
    assert remove_empty([(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d')])==[('',), ('a', 'b'), ('a', 'b', 'c'), 'd']  
    assert remove_empty([(), (), ('',), ("python"), ("program")])==[('',), ("python"), ("program")]  
    assert remove_empty([(), (), ('',), ("java")])==[('',),("java") ]  
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
