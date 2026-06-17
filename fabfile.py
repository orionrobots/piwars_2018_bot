import os
from subprocess import check_call
import pprint

def test():
    env = os.environ
    env['PYTHONPATH'] = 'mocks' + os.path.pathsep + os.path.abspath('.') + os.path.pathsep + os.getenv('PYTHONPATH', '')
    print(env['PYTHONPATH'])
    check_call('py -mpytest tests', shell=True, env=env)
