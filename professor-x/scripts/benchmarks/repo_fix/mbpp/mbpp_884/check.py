import sys
from solution import *
try:
    assert all_Bits_Set_In_The_Given_Range(10,2,1) == True 
    assert all_Bits_Set_In_The_Given_Range(5,2,4) == False
    assert all_Bits_Set_In_The_Given_Range(22,2,3) == True 
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
