import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

# Step 1: Read data
data = pd.read_csv("data.csv")

# Step 2: Analyze data
summary = data.describe(include='all')

# Step 3: Generate PDF
def generate_pdf(data, summary, filename="output_report.pdf"):
    doc = SimpleDocTemplate(filename, pagesize=A4)
    elements = []

    styles = getSampleStyleSheet()
    title = Paragraph("Automated Data Analysis Report", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 12))

    # Add raw data table
    elements.append(Paragraph("Dataset", styles['Heading2']))
    data_table = [list(data.columns)] + data.values.tolist()
    table = Table(data_table)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER')
    ]))
    elements.append(table)
    elements.append(Spacer(1, 12))

    # Add summary statistics
    elements.append(Paragraph("Summary Statistics", styles['Heading2']))
    summary_table = [list(summary.columns)] + summary.round(2).values.tolist()
    summary_table.insert(0, ["Metric"] + list(summary.columns))
    for i, index in enumerate(summary.index):
        summary_table[i+1].insert(0, index)
    table2 = Table(summary_table)
    table2.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER')
    ]))
    elements.append(table2)

    doc.build(elements)
    print(f"✅ Report saved as {filename}")

generate_pdf(data, summary)
