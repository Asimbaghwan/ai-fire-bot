import os
config_path = os.path.join(os.getcwd(), '.git', 'config')
with open(config_path, 'r', encoding='utf-8') as f:
    content = f.read()
if '[remote "origin"]' not in content:
    with open(config_path, 'a', encoding='utf-8') as f:
        f.write('\n[remote "origin"]\n')
        f.write('    url = https://github.com/Asimbaghwan/ai-fire-bot.git\n')
        f.write('    fetch = +refs/heads/*:refs/remotes/origin/*\n')
    print('REMOTE_CONFIG_ADDED')
else:
    print('REMOTE_ALREADY_PRESENT')
