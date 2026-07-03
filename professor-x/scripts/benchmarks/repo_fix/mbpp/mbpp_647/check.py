import sys
from solution import *
try:
    assert split_upperstring("PythonProgramLanguage")==['Python','Program','Language']
    assert split_upperstring("PythonProgram")==['Python','Program']
    assert split_upperstring("ProgrammingLanguage")==['Programming','Language']
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
