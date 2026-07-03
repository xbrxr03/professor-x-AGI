import sys
from solution import *
try:
    assert count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"])== '2'
    assert count_reverse_pairs(["geeks", "best", "for", "skeeg"]) == '1'
    assert count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]) == '2' 
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
