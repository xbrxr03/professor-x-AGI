import sys
from solution import *
try:
    assert n_common_words("python is a programming language",1)==[('python', 1)]
    assert n_common_words("python is a programming language",1)==[('python', 1)]
    assert n_common_words("python is a programming language",5)==[('python', 1),('is', 1), ('a', 1), ('programming', 1), ('language', 1)]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
