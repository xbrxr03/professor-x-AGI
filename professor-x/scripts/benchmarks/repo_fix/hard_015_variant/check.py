import sys
from caller import invoke
try:
    assert invoke(lambda n:(n==3, n), 3)==3
    print('ok');sys.exit(0)
except AssertionError:
    print('FAIL');sys.exit(1)
