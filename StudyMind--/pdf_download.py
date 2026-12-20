from io import BytesIO
from reportlab.pdfgen.canvas import Canvas


def pdf(rows):
    buf = BytesIO()
    c = Canvas(buf, pagesize=(595, 842))
    c.setTitle("StudyMind AI | Study routine")
    for i, r in enumerate(rows):
        if i % 32 == 0:
            if i:
                c.showPage()
            c.setFillColorRGB(0.06, 0.19, 0.28)
            c.setFont("Helvetica-Bold", 19)
            c.drawString(32, 790, "StudyMind AI   /   Study routine")
            c.setFont("Helvetica", 10)
            c.drawRightString(560, 790, f"Page {1+i//32}")
            for x, k in zip([32, 117, 216, 480], r):
                c.drawString(x, 754, k)
        y = 730 - 21 * (i % 32)
        if i % 2 == 0:
            c.setFillColorRGB(0.92, 0.97, 0.96)
            c.rect(26, y - 5, 540, 20, fill=1, stroke=0)
        c.setFillColorRGB(0.06, 0.19, 0.28)
        for x, v in zip([32, 117, 216, 480], r.values()):
            c.setFont(
                "Helvetica", min(10, 2500 / max(1, c.stringWidth(v, "Helvetica", 10)))
            )
            c.drawString(x, y, v)
    c.save()
    return buf.getvalue()
