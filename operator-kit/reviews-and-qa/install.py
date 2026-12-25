"""Install only the listed payload into a new directory."""
import argparse
import json
from pathlib import Path
import shutil

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('directory', type=Path)
dest = parser.parse_args().directory
files = json.loads((root / 'files.json').read_text())
source = root / 'package'
for item in files:
    path = Path(item)
    if path.is_absolute() or '..' in path.parts or not (source / path).resolve().is_file():
        parser.error('invalid package entry')
    if source not in (source / path).resolve().parents:
        parser.error('entry outside package')
try:
    dest.mkdir(parents=True, exist_ok=False)
except FileExistsError:
    parser.error('destination already exists, choose a new directory')
for item in files:
    target = dest / item
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('xb') as out, (source / item).open('rb') as inp:
        shutil.copyfileobj(inp, out)
print('Installed', len(files), 'files in', dest)
