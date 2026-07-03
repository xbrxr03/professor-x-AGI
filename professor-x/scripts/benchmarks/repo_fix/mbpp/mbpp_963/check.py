import sys
from solution import *
try:
    assert discriminant_value(4,8,2)==("Two solutions",32)
    assert discriminant_value(5,7,9)==("no real solution",-131)
    assert discriminant_value(0,0,9)==("one solution",0)
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
