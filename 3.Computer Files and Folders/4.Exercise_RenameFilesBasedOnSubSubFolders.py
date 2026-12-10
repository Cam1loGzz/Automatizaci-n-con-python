from pathlib import Path

root_dir=Path('datos/files')
file_paths=root_dir.glob("*/**")
for path in file_paths:
    if path.is_file():
        if path.parts[-3]=='2021' or path.parts[-3]=='2022':
            subfolders = path.parts[-3:-1]
            new_filename='-'.join(subfolders)+'-'+path.name
            new_filepath=path.with_name(new_filename)
            print(new_filepath)
            path.rename(new_filepath)
