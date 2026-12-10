from pathlib import Path
from datetime import datetime

root_dir=Path('datos/files2')
file_paths=root_dir.glob('**/*')
for path in file_paths:
    if path.is_file():
        created_date=datetime.fromtimestamp(path.stat().st_ctime)
        created_date_str=created_date.strftime("%Y-%m-%d_%H-%M-%S")
        new_filename=created_date_str+'-'+path.name
        new_filepath=path.with_name(new_filename)
        path.rename(new_filepath)
        