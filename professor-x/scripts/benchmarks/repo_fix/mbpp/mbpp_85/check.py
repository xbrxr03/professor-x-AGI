import sys
from solution import *
try:
    assert surfacearea_sphere(10)==1256.6370614359173
    assert surfacearea_sphere(15)==2827.4333882308138
    assert surfacearea_sphere(20)==5026.548245743669
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
