from pathlib import Path

p1= Path('datos/files/abc.txt')

if p1.exists():
    with open(p1,'r') as file:
        print(file.read())

p2= Path('datos/files/ghi.txt')

if p2.exists():
    with open(p2,'r') as file:
        print(file.read())
else: 
    print("no existe la ruta")

p3=Path('datos/files/jkl.txt')
if not p3.exists():
    with open(p3,'w') as file:
        file.write("Content 3")
else: 
    print("ya existe la ruta")

print (p1.name)
print(p1.stem)
print(p1.suffix)

p4=Path('datos/files')
print(list(p4.iterdir()))
for item in p4.iterdir():
    print(item)