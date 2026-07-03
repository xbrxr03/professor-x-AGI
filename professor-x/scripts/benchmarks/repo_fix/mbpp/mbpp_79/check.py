import sys
from solution import *
try:
    assert word_len("Hadoop") == False
    assert word_len("great") == True
    assert word_len("structure") == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
