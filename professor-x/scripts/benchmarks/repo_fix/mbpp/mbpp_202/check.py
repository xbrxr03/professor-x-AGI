import sys
from solution import *
try:
    assert remove_even("python")==("pto")
    assert remove_even("program")==("porm")
    assert remove_even("language")==("lnug")
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
