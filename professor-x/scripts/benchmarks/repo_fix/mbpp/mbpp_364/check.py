import sys
from solution import *
try:
    assert min_flip_to_make_string_alternate("0001010111") == 2
    assert min_flip_to_make_string_alternate("001") == 1
    assert min_flip_to_make_string_alternate("010111011") == 2 
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
