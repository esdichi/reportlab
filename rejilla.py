from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

c = canvas.Canvas("cuadricula.pdf", pagesize=A4)
width, height = A4

# Configuración de estilo para la rejilla
c.setLineWidth(0.1)
c.setStrokeColor(colors.lightgrey)
c.setFont("Helvetica", 3)  # Fuente minúscula para que quepan los números

paso = 20  # Paso de la rejilla (cada 20 puntos)

# --- BUCLE PARA DIBUJAR Y NUMERAR TODO ---
for x in range(0, int(width), paso):
    for y in range(0, int(height), paso):
        # Dibujar líneas
        c.setStrokeColor(colors.lightgrey)
        c.line(x, 0, x, height) # Vertical
        c.line(0, y, width, y)  # Horizontal
        
        # Dibujar el texto de la coordenada en cada cruce
        c.setFillColor(colors.grey)
        # Formato: "X,Y"
        c.drawString(x + 1, y + 1, f"{x},{y}")

# --- MARCADOR DE EJES PRINCIPALES (Para que resalten) ---
c.setStrokeColor(colors.red)
c.setLineWidth(0.5)
c.line(0, 0, width, 0) # Eje X base
c.line(0, 0, 0, height) # Eje Y base

# --- EJEMPLO DE USO ---
c.setFillColor(colors.red)
c.setFont("Helvetica-Bold", 10)
c.drawString(100, 400, "ESTOY EN EL PUNTO 100, 400")

c.save()