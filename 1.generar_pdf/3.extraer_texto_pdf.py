import fitz

with fitz.open("datos/students.pdf") as pdf:
    text=''
    for page in pdf:
        text=text+page.get_text()
        print(text)

    page1=pdf[0]