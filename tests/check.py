"""Offline integration checks. All installation writes go to a temporary folder."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote

root = Path(__file__).resolve().parents[1]
def run(*args):
    return subprocess.run([sys.executable, *args], cwd=root, timeout=15, capture_output=True, text=True)

sync = run('tools/sync.py', '--check')
assert sync.returncode == 0, sync.stderr
context = json.loads((root/'context.js').read_text().split(' = ',1)[1].strip()[:-1])
with tempfile.TemporaryDirectory() as tmp:
    first = run('tools/install.py', tmp)
    assert first.returncode == 0, first.stderr
    folder = Path(tmp)/'rage-prompting'
    skill = (folder/'SKILL.md').read_text()
    links = re.findall(r'\]\(([^)]+)\)', skill)
    assert set(links) == {'references/brain.md','references/booth.md'}
    for name in ['SKILL.md',*links]:
        data = (folder/name).read_text()
        assert data == (root/'rage-prompting'/name).read_text() and data in context
    assert 'First decision' in skill and 'pure celebration' in skill and 'genuine pause' in skill
    assert 'persona-output' not in context and 'trial-revised' not in context
    assert 'Fresh input' not in context and 'Fail if' not in context
    assert all(x in context for x in ['xQc Behind the Rant','Director Decisions','Olv6L7RkxQ8','Video Breakdown','Voice Booth','Replay Lab','I_DQY3v5Hfo','cDvkGrQkSs4'])
    (folder/'SKILL.md').write_text('edited')
    assert 'Refusing to overwrite' in run('tools/install.py',tmp).stderr
    assert (folder/'SKILL.md').read_text() == 'edited'
for href in re.findall(r'\]\(([^)]+)\)', (root/'README.md').read_text()):
    if not href.startswith('https://'):
        assert (root/unquote(href)).exists(), href
print('PASS: context sync, isolated install, skill links, both video IDs, no answer table, overwrite refusal, README links')
vault = root/'rage-prompting-vault'
if vault.is_dir():
    import hashlib
    records = json.loads((vault/'.raw/.manifest.json').read_text())['sources']
    trials = [r for r in records if r['path'].startswith('.raw/sources/trial-')]
    assert len(trials) == 4
    assert sum(r['source_type']=='youtube-captions' for r in records)==3
    assert any(r['path'].endswith('/persona-output.txt') for r in records)
    for record in records:
        raw = (vault/record['path']).resolve()
        assert raw.is_relative_to((vault/'.raw/sources').resolve())
        assert hashlib.sha256(raw.read_bytes()).hexdigest() == record['sha256']
    print(f'PASS: {len(records)} local source hashes')
