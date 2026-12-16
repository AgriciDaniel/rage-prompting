"""Refresh the portable skill and the offline prompt builder from the vault."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'rage-prompting'
NOTES = ROOT / 'brain/assets/template-brain/wiki/deliverables'


def extract():
    sections = ['# Brainstein field notes\n\nGenerated from the Rage Prompting Brain. Edit the vault and run python3 tools/sync.py.']
    for name in ('xQc Behind the Rant', 'Director Decisions', 'Voice Booth', 'Video Breakdown', 'Replay Lab'):
        body = (NOTES / (name + '.md')).read_text().split('\n---\n', 1)[1].strip()
        body = body.split('[[Index]]')[0].strip()
        if name == 'Video Breakdown':
            # Keep local measurement notes out of the model's performance instructions.
            body = body.split('## Visual and caption check')[0] + '## The edit' + body.split('## The edit', 1)[1]
        if name == 'Replay Lab':
            # Never give the model the fixture inputs or answer key.
            body = body.split('| Fresh input')[0].strip()
        sections.append(body)
    return '\n\n'.join(sections) + '\n'


def context():
    return '\n\n'.join([(SKILL / 'SKILL.md').read_text(), extract(),
                        (SKILL / 'references/booth.md').read_text()])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    outputs = {
        SKILL / 'references/brain.md': extract(),
        ROOT / 'context.js': 'const rageContext = ' + json.dumps(context(), ensure_ascii=False) + ';\n'
    }
    for path, content in outputs.items():
        if args.check:
            if not path.is_file() or path.read_text() != content:
                raise SystemExit(f'Stale or missing {path.name}. Run python3 tools/sync.py')
        else:
            path.write_text(content)
        print(path.name, 'OK')
