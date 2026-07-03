import sys
from solution import *
try:
    assert check_Type_Of_Triangle(1,2,3) == "Obtuse-angled Triangle"
    assert check_Type_Of_Triangle(2,2,2) == "Acute-angled Triangle"
    assert check_Type_Of_Triangle(1,0,1) == "Right-angled Triangle"
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
