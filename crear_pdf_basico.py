from fpdf import FPDF

#orientación vertical , unidad estandar y formato A4
pdf=FPDF(orientation='P',unit='pt', format='A4')
#Agrego una pagina y una imagen de anch 80,alto 50 y posición x=250
pdf.add_page()
pdf.image('7844f8f13411dd0dcb8a6cc7853592d6.png',w=80, h=50,x=250)

#elegimos la fuente y creamos una celda para escribir, border=1 marca la celda, ln= salto de linea
pdf.set_font(family='Times', style='B',size=24)
pdf.cell(w=0,h=25,txt="BMW M2",align='C',border=1,ln=1)

pdf.set_font(family='Times', style='B',size=14)
pdf.cell(w=0,h=15,txt="Descripción:",ln=1)

pdf.set_font(family='Times',size=12)
#ocupamos variable para ingresar texto largo, multi_cell para texto muy largo 
txt1="el M2 está propulsado por el motor turboalimentado de seis cilindros en línea N55B30T0 de 3.0 litros con una potencia de 272 kW (365 HP) a 6.500 rpm y 465 N·m (343 lb·pie) entre 1.450 y 4.750 rpm, mientras que una función de sobreimpulso aumenta temporalmente el par a 500 N·m (369 lb·pie).[4] El M2 cuenta con pistones reforzados y componentes de suspensión delantera y trasera de aluminio más ligeros, lo que da como resultado una reducción de peso de 5 kg (11 lb).[5] El M2 está disponible con transmisión manual de 6 velocidades o con transmisión de doble embrague de 7 velocidades.[6] 0-100 Los tiempos de aceleración km/h son de 4,5 segundos para los modelos con transmisión manual [7] y de 4,3 segundos para los modelos equipados con la transmisión de doble embrague de 7 velocidades.[8] La velocidad máxima está limitada a 250 km/h (155 mph) pero podría extenderse a 270 km/h (168 mph) con el paquete M Driver opcional"
pdf.multi_cell(w=0,h=15,txt=txt1,ln=1)

#w=0 todo el ancho, aumentar w implica mayor ancho
pdf.set_font(family='Times', style='B',size=14)
pdf.cell(w=100,h=25,txt="",ln=1)

pdf.set_font(family='Times', style='B',size=14)
pdf.cell(w=100,h=25,txt="Tipo:")

pdf.set_font(family='Times',size=14)
pdf.cell(w=100,h=25,txt="Automóvil deportivo",ln=1)

pdf.set_font(family='Times', style='B',size=14)
pdf.cell(w=100,h=25,txt="Carroceria:")

pdf.set_font(family='Times',size=14)
pdf.cell(w=100,h=25,txt="Coupe 2 puertas",ln=1)

pdf.output('output.pdf')
