from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import io
from PIL import Image

def build_pdf(arr, kp, metrics):
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=A4)
    c.drawString(50,800,'Informe Ergonómico')
    c.showPage()
    c.save()
    buf.seek(0)
    return buf.getvalue()
