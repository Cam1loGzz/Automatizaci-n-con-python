from pathlib import Path

root_dir=Path('.')
search='14'

for path in root_dir.rglob("*"):
    if search in path.stem:
        print(path.absolute())