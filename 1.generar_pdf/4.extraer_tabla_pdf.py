import tabula
#recibe el path y la pagina donde esta la tabla
table=tabula.read_pdf("datos/weather.pdf",pages=1)
print(table)
print(type(table[0]))
table[0].to_csv('resultados/output.csv',index=None)