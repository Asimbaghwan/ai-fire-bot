import os, shutil, sys
print('python_exec', sys.executable)
print('git_which', shutil.which('git'))
keys = [k for k in os.environ.keys() if any(x in k.upper() for x in ['GITHUB','GH','TOKEN','PAT','NETRC','USER','EMAIL'])]
print('env_keys', sorted(keys))
for k in sorted(keys):
    print(k, '=>', 'SET' if os.environ[k] else 'EMPTY')
