"""Run from the extracted root."""
import json
import subprocess
import tempfile
from pathlib import Path

folder = Path(__file__).parent
command = next(line.split() for line in (folder / 'README.md').read_text().splitlines()
               if line.startswith('python3 growth-kit/') and 'report.py' in line)
load = lambda name: json.loads((folder / name).read_text())
assert json.loads(subprocess.check_output(command)) == load('expected.json')
cases = load('checks.json') + [['authorized', False, None], ['', {}, None],
                              ['', None, None], ['', '', None], ['', '{', None]]


def key(obj, name):
    return int(name) if isinstance(obj, list) else name.replace('_DOT_', '.')


with tempfile.TemporaryDirectory() as temp:
    path = Path(temp) / 'case.json'
    for field, value, expected in cases:
        obj = load('input.json')
        if field:
            parts = field.split('.')
            target = obj
            for part in parts[:-1]:
                target = target[key(target, part)]
            target[key(target, parts[-1])] = value
        else:
            obj = value
        path.write_text(obj if isinstance(obj, str) else json.dumps(obj))
        result = subprocess.run(command[:-1] + [str(path)], capture_output=True)
        if expected is None:
            assert result.returncode == 1 and not result.stdout and result.stderr.startswith(b'Invalid'), field
        else:
            assert result.returncode == 0, field
            for lookup, answer in expected.items():
                actual = json.loads(result.stdout)
                for part in lookup.split('.'):
                    actual = actual[key(actual, part)]
                assert actual == answer, (field, actual, answer)
print(folder.name, len(cases) + 1, 'checks passed')
