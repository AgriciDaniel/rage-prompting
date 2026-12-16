"""Copy the standalone translator and references to a new skill directory."""
import argparse
import shutil
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
args = argparse.ArgumentParser(description=__doc__)
args.add_argument('skills_root', type=Path, help='Parent folder for the new rage-prompting directory')
dest = args.parse_args().skills_root.expanduser() / 'rage-prompting'
subprocess.run([sys.executable, str(root / 'tools/sync.py'), '--check'], check=True)
source = root / 'rage-prompting'
names = ['SKILL.md', 'references/booth.md', 'references/brain.md']
for name in names:
    file = source / name
    if not file.is_file() or file.is_symlink() or not file.resolve().is_relative_to(source.resolve()):
        raise SystemExit(f'Invalid source {name}')
if dest.exists() or dest.is_symlink():
    raise SystemExit(f'Refusing to overwrite {dest}')
dest.mkdir(parents=True, exist_ok=False)
(dest / 'references').mkdir()
for name in names:
    shutil.copyfile(source / name, dest / name)
print('Installed translator at', dest)
