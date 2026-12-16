"""Validate the tracked release or an extracted GitHub archive."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import unquote

root = Path(__file__).resolve().parents[1]
if (root / '.git').exists():
    names = subprocess.check_output(['git', 'ls-files', '-z'], cwd=root).decode().split('\0')[:-1]
    files = [Path(n) for n in names]
else:
    generated = {'node_modules', '__pycache__', 'brain/dist', 'brain/examples'}
    files = [p.relative_to(root) for p in root.rglob('*') if not p.is_dir()
             and not any(q.as_posix() in generated or q.name == '__pycache__'
                         for q in p.relative_to(root).parents)]

media = {'assets/opening.mp4', 'assets/replay.gif', 'assets/rage.gif', 'assets/reactions.png'}
assert media <= set(map(str, files))
for rel in files:
    path = root / rel
    assert not path.is_symlink() and path.is_file(), rel
    assert not set(rel.parts).intersection({
        '.raw', '.trash', 'production', 'node_modules', 'dist', 'examples',
        'rage-prompting-vault', 'recordings', 'plugins', '__pycache__'}), rel
    assert not rel.name.startswith(('.env', 'workspace', 'credentials', 'id_rsa')), rel
    if str(rel) in media:
        continue
    assert rel.suffix in {'.md', '.py', '.html', '.js', '.cjs', '.json', '.toml',
                          '.svg', '.base', '.css', '.canvas', '.yaml', '.yml', '.sh'} or (
                              rel.name in {'LICENSE', '.gitignore'}), rel
    data = path.read_text()
    assert not re.search(r'/(?:var/)?home/[\w.-]+/|/Users/[\w.-]+/|[A-Z]:\\Users\\[\w.-]+\\', data), rel
    if rel.suffix == '.md':
        for link in re.findall(r'\]\(([^)]+)\)', data):
            if link.startswith(('https://', 'http://', '#', 'mailto:')):
                continue
            target = (path.parent / unquote(link.split('#')[0])).resolve()
            assert target.is_relative_to(root) and target.exists(), (rel, link)

def lint(folder, *args):
    return subprocess.run([sys.executable, '-B', 'brain/scripts/lint_vault.py',
                           '--vault', str(folder), '--json', *args], cwd=root,
                          capture_output=True, timeout=10, text=True)

with tempfile.TemporaryDirectory() as temp:
    vault = Path(temp) / 'vault'
    shutil.copytree(root / 'brain/assets/template-brain', vault)
    assert lint(vault, '--template').returncode == 0
    assert '.raw/.manifest.json' in lint(vault).stdout
    (vault / '.raw').mkdir()
    assert 'template must not contain' in lint(vault, '--template').stdout
    (vault / '.raw').rmdir()
    (vault / 'template-manifest.json').write_text(json.dumps({'sources': [{}]}))
    assert 'template manifest must be empty' in lint(vault, '--template').stdout
print(f'PASS: {len(files)} files, media allowlist, local paths, Markdown links and vault isolation')
