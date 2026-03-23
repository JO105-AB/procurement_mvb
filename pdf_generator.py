from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.platypus import Table, TableStyle

def generate_rfq(pr):
    # PDF file name
    file_name = f"RFQ_{pr['pr_number']}.pdf"
    
    c = canvas.Canvas(file_name, pagesize=letter)
    width, height = letter

    # Document title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(180, 750, "REQUEST FOR QUOTATION (RFQ)")

    # Basic PR information
    c.setFont("Helvetica", 12)
    c.drawString(50, 720, f"RFQ Number: RFQ-{pr['id']}")
    c.drawString(50, 700, f"PR Number: {pr['pr_number']}")
    c.drawString(50, 680, f"Requester: {pr['requester']}")

    # Material information in a table
    data = [
        ["Product Name", "Material", "Quantity", "Unit"],
        [pr['product_name'], pr['material'], pr['quantity'], pr['unit']]
    ]

    table = Table(data, colWidths=[120, 150, 80, 60])
    style = TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
    ])
    table.setStyle(style)
    
   # Specify the table position on the page
    table.wrapOn(c, width, height)
    table.drawOn(c, 50, 620)

   # Instructions for the vendor
    c.drawString(50, 580, "Please provide your quotation before the due date.")
    c.drawString(50, 560, "Thank you for your cooperation.")

    # Save the file
    c.save()
    return file_name