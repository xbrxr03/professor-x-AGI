import sys
from solution import *
try:
    assert volume_cone(5,12)==314.15926535897927
    assert volume_cone(10,15)==1570.7963267948965
    assert volume_cone(19,17)==6426.651371693521
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
