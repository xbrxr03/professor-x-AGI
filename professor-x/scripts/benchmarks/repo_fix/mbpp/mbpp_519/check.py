import sys
from solution import *
try:
    assert volume_tetrahedron(10)==117.85
    assert volume_tetrahedron(15)==397.75
    assert volume_tetrahedron(20)==942.81
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
