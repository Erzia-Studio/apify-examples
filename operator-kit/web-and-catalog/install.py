from pathlib import Path
import shutil
import sys

if len(sys.argv) != 2:
    sys.exit("Pass one new destination directory")
src = Path(__file__).resolve().parent / "package"
dst = Path(sys.argv[1]).resolve()
if src in dst.parents or dst.exists():
    sys.exit("Choose a new directory outside package")
try:
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
except OSError as exc:
    sys.exit(str(exc))
