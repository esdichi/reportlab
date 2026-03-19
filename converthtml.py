from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

c = canvas.Canvas("solucion_final.pdf", pagesize=A4)
width, height = A4
estilos = getSampleStyleSheet()

# 2. CREAR UN ESTILO PROPIO (Aquí se define la alineación y tamaño)
estilo_titulo = ParagraphStyle(
    'TituloPersonalizado',
    parent=estilos['Normal'],
    fontSize=20,
    textColor=colors.blue,
    alignment=1, # 1 es centrado
    spaceAfter=20
)

estilo_cuerpo = estilos["Normal"]

texto_titulo = "<b>TÍTULO MAQUETADO</b>"
texto_cuerpo = """
<br/><br/>Este es un ejemplo de <b>negrita</b>, <i>cursiva</i> y 
<font color="green">color verde</font> usando etiquetas nativas.<br/>
<br/><u>Subrayado importante aquí</u>
"""
# 4. Crear los objetos Paragraph
p1 = Paragraph(texto_titulo, estilo_titulo)
p2 = Paragraph(texto_cuerpo, estilo_cuerpo)

# 5. Dibujarlos por separado
p1.wrapOn(c, 450, 100)
p1.drawOn(c, 70, 750)
p2.wrapOn(c, 450, 600)
p2.drawOn(c, 70, 600)

c.save()