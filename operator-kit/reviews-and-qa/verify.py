"""Exercise documented commands from a clean temporary folder."""
import json
from pathlib import Path
import re
import shlex
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
if not __debug__:
    sys.exit('Run without optimization to enable assertions.')


def run(args, cwd, code=0):
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    assert result.returncode == code, (args, result.stderr, result.stdout)
    return result.stdout


def commands(path):
    return [shlex.split(line) for line in path.read_text().splitlines() if line.startswith('python3 ')]


def read(path):
    return json.loads(path.read_text())


with tempfile.TemporaryDirectory(prefix='clean preview ') as directory:
    clean = Path(directory)
    dest = clean / 'Installed tools'
    install = ['python3', str(root / 'install.py'), dest.name]
    run(install, clean)
    run(install, clean, 2)
    manifest = read(root / 'files.json')
    assert sorted(str(f.relative_to(dest)) for f in dest.rglob('*') if f.is_file()) == manifest
    for f in manifest:
        assert (dest / f).read_bytes() == (root / 'package' / f).read_bytes()
    for doc in root.rglob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
            assert link.startswith('https://') or (doc.parent / link).is_file(), link
    skills = list(dest.glob('skills/*/SKILL.md'))
    assert len(skills) == 6
    preview = {}
    for skill in skills:
        front = skill.read_text().split('---')[1]
        assert re.fullmatch(r'\nname: [a-z0-9]+(-[a-z0-9]+)*\ndescription: [^:\n]{1,1024}\n', front)
        assert 'name: ' + skill.parent.name + '\n' in front and len(skill.parent.name) <= 64
        assert len(commands(skill)) == 2
        for cmd in commands(skill):
            preview[cmd[3]] = json.loads(run(cmd, dest))
    checked = 0
    for guide in dest.glob('actors/*/README.md'):
        assert len(commands(guide)) == 2
        for cmd in commands(guide):
            case = cmd[3]
            expected = read(guide.parent / (case + '.expected.json'))
            assert json.loads(run(cmd, clean)) == expected == preview[case]
            assert json.loads(run(cmd, clean)) == expected
            fixture = clean / cmd[-1]
            test = clean / 'edited batch.json'
            cmd[-1] = str(test)

            def check(obj, status):
                test.write_text(json.dumps(obj) if not isinstance(obj, str) else obj)
                report = json.loads(run(cmd, clean, 0 if status == 'clear' else 2))
                assert report['status'] == status, (case, report)
                if status == 'clear':
                    assert report['queue'] == [] and report['checked'] == 1
                else:
                    assert 'queue' not in report

            data = read(fixture)
            check(dict(data, rows=data['rows'][1:]), 'clear')
            check(dict(data, complete=False), 'incomplete')
            check(dict(data, rows=[]), 'incomplete')
            check(dict(data, authorized=False), 'blocked')
            check(dict(data, rows=data['rows'] * 2), 'invalid')
            check('{', 'invalid')
            check('', 'invalid')
            row = data['rows'][1]
            key = list(row)[1]
            row[key] = -1
            check(data, 'invalid')
            del row[key]
            check(data, 'incomplete')
            checked += 1
            print(case, 'passed')
    assert checked == len(preview) == 12
    print('12 cases x 12 checks, 6 skill structures, links, install and overwrite refusal passed')
