import tabula

table=tabula.read_pdf("datos/Table+and+Text.pdf",pages=1)
table[0].to_excel('resultados/output.xlsx')