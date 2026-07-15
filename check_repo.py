import os
from dulwich import porcelain
from dulwich.repo import Repo
path = r"C:\Users\dell\Documents\PlatformIO\Projects\gg"
os.chdir(path)
print('cwd', os.getcwd())
print('.git exists', os.path.isdir(os.path.join(path, '.git')))
print('HEAD file', open(os.path.join(path, '.git', 'HEAD')).read().strip())
repo = Repo(path)
print('refs', list(repo.refs.keys()))
try:
    head = repo.refs[b'refs/heads/master']
    print('master ref exists', head)
except Exception as e:
    print('master missing', type(e).__name__, e)
try:
    print('status', porcelain.status(repo))
except Exception as e:
    print('status error', type(e).__name__, e)
