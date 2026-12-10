from pathlib import Path

#direccion root y el iterador para obtener los archivos dentro de este
root_dir=Path('datos/files')
file_paths=root_dir.iterdir()

#recorremos los archivos, creamos el nuevo nombre y usamos path.with_name para no perder la ruta principal ya que usara como main, donde este el codigo que lo corre.
for path in file_paths:
    new_filenames="new-"+path.stem+path.suffix
    new_path=path.with_name(new_filenames)
    path.rename(new_path)
