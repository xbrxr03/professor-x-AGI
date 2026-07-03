import sys
from solution import *
try:
    assert Check_Solution(2,5,2) == "2 solutions"
    assert Check_Solution(1,1,1) == "No solutions"
    assert Check_Solution(1,2,1) == "1 solution"
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
