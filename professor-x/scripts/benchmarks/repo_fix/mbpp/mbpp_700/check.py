import sys
from solution import *
try:
    assert count_range_in_list([10,20,30,40,40,40,70,80,99],40,100)==6
    assert count_range_in_list(['a','b','c','d','e','f'],'a','e')==5
    assert count_range_in_list([7,8,9,15,17,19,45],15,20)==3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
