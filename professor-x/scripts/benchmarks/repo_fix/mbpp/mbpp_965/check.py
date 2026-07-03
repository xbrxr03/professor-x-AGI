import sys
from solution import *
try:
    assert camel_to_snake('PythonProgram')==('python_program')
    assert camel_to_snake('pythonLanguage')==('python_language')
    assert camel_to_snake('ProgrammingLanguage')==('programming_language')
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
