import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def generate_pdf_report(report_data, output_path):
    """
    Generates a clean PDF diagnostic report using ReportLab.
    """
    c = canvas.Canvas(output_path, pagesize=letter)
    width, height = letter
    
    c.setFont("Helvetica-Bold", 20)
    c.drawString(50, height - 50, "CROPDOCTOR AI - Diagnostic Report")
    
    c.setFont("Helvetica", 10)
    c.drawString(50, height - 70, f"Date: {report_data.get('date', 'N/A')}")
    c.drawString(50, height - 85, f"Report ID: {report_data.get('id', 'N/A')}")
    
    c.line(50, height - 95, width - 50, height - 95)
    
    y = height - 130
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Inspection Parameters:")
    
    y -= 25
    c.setFont("Helvetica", 11)
    c.drawString(50, y, f"Selected Crop: {report_data.get('crop', 'N/A')}")
    y -= 20
    c.drawString(50, y, f"Observed Symptoms: {report_data.get('symptoms', 'N/A')}")
    y -= 20
    c.drawString(50, y, f"Possible Condition Match: {report_data.get('possible_match', 'N/A')}")
    y -= 20
    c.drawString(50, y, f"Model Confidence Score: {report_data.get('confidence', 0)}%")
    
    y -= 40
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Advisory Notes & Safe Next Steps:")
    
    y -= 25
    c.setFont("Helvetica", 10)
    text_obj = c.beginText(50, y)
    text_obj.setFont("Helvetica", 10)
    
    notes = report_data.get('notes', 'No additional notes provided.')
    for line in notes.split('\n'):
        text_obj.textLine(line)
    c.drawText(text_obj)
    
    y -= 100
    c.setFont("Helvetica-Oblique", 9)
    c.drawString(50, 50, "Disclaimer: CropDoctor AI provides preliminary decision support, not a confirmed agricultural diagnosis.")
    
    c.save()
