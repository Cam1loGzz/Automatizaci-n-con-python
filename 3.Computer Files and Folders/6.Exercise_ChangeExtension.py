from pathlib import Path
root_dir=Path('datos/files2/Change')
file_paths=root_dir.rglob("*.txt")
for path in file_paths:
    if path.is_file():        
        new_filepath=path.with_suffix(".csv")
        print(new_filepath)
        path.rename(new_filepath)