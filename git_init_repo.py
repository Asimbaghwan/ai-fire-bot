import os
from dulwich import porcelain
path = r"C:\Users\dell\Documents\PlatformIO\Projects\gg"
os.chdir(path)
repo = porcelain.init(path)
files = []
for root, dirs, names in os.walk(path):
    if ".git" in dirs: dirs.remove(".git")
    if ".pio" in dirs: dirs.remove(".pio")
    if ".vscode" in dirs: dirs.remove(".vscode")
    for name in names:
        if name == ".git":
            continue
        files.append(os.path.relpath(os.path.join(root, name), path))
porcelain.add(repo, files)
author_name = os.environ.get("USERNAME", "user")
author = f"{author_name} <{author_name}@localhost>".encode("utf-8")
porcelain.commit(repo, message=b"Initial commit - fire bot sketch", author=author)
print("GIT_INIT_COMMIT_OK")
