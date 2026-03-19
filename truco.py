from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors

c = canvas.Canvas("truco.pdf", pagesize=A4)
width, height = A4

c.setFillColor(colors.white)
c.rect(0, 0, width, height, fill=1, stroke=0)

c.drawImage("plantilla.png", 0, 0, width=width, height=height, mask='auto')

c.setFont("Helvetica", 12)
c.setFillColor(colors.black)

c.drawString(3*cm, height - 5*cm, "Cliente: Juan Pérez")
c.drawString(3*cm, height - 6*cm, "Fecha: 19 de Marzo, 2026")
c.drawString(3*cm, height - 7*cm, "ID Factura: #A-5542")

c.save()