import sys
from solution import *
try:
    assert string_to_list("python programming")==['python','programming']
    assert string_to_list("lists tuples strings")==['lists','tuples','strings']
    assert string_to_list("write a program")==['write','a','program']
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
