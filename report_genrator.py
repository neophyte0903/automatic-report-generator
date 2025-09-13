# report_generator.py
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet

def create_report(kpis, chart_paths, filename):
    """
    Generate a PDF report with KPIs and chart images.

    kpis: dict of metrics
    chart_paths: list of image file paths
    filename: output pdf path
    """
    doc = SimpleDocTemplate(filename, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    # Title
    story.append(Paragraph("Automatic Report", styles["Title"]))
    story.append(Spacer(1, 20))

    # Executive Summary
    story.append(Paragraph("Executive Summary: Auto-generated insights.", styles["Normal"]))
    story.append(Spacer(1, 20))

    # KPI Table
    table_data = [["Metric", "Value"]] + [[k, str(v)] for k, v in kpis.items()]
    table = Table(table_data)
    table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), "#d0d0d0")]))
    story.append(table)
    story.append(Spacer(1, 20))

    # Charts
    for p in chart_paths:
        story.append(Image(p, width=400, height=250))
        story.append(Spacer(1, 20))

    doc.build(story)
    return filename
