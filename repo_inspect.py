import os
from dulwich import porcelain
from dulwich.repo import Repo
path = r"C:\Users\dell\Documents\PlatformIO\Projects\gg"
os.chdir(path)
repo = Repo(path)
print('refs:', list(repo.refs.keys()))
print('.git HEAD contents:', open(os.path.join(path, '.git', 'HEAD')).read().strip())
print('remote config exists:', os.path.exists(os.path.join(path, '.git', 'config')))
files = []
for root, dirs, names in os.walk(path):
    if '.git' in dirs: dirs.remove('.git')
    if '.pio' in dirs: dirs.remove('.pio')
    if '.vscode' in dirs: dirs.remove('.vscode')
    for name in names:
        files.append(os.path.relpath(os.path.join(root, name), path))
print('file count', len(files))
if b'refs/heads/master' not in repo.refs:
    print('creating initial commit...')
    porcelain.add(repo, files)
    porcelain.commit(repo, message=b'Initial commit - fire bot sketch', author=b'dell <dell@localhost>')
    print('commit created')
else:
    print('master branch exists, not creating commit')
