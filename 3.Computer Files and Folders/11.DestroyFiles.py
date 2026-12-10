from pathlib import Path

root_dir=Path('datos/destino')

for path in root_dir.glob("*.csv"):
    with open(path,'wb') as file:
        file.write(b'')
    path.unlink()

