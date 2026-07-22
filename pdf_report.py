"""
pdf_report.py
Generates a clinical-style PDF screening report for RetinaVision AI.

Usage (from blindness.py, inside OpenFile, after you get your prediction):

    from pdf_report import generate_pdf_report

    pdf_path = generate_pdf_report(
        image_path=a,
        username=username,
        predicted_class=predicted_class,
        confidence=confidence,
        probabilities=probabilities,
        recommendation=recommendation
    )
    messagebox.showinfo("Report Saved", f"PDF report saved to:\n{pdf_path}")
"""

import os
from datetime import datetime

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image as RLImage,
    Table, TableStyle, HRFlowable
)

CLASSES = ['No DR', 'Mild', 'Moderate', 'Severe', 'Proliferative DR']


def generate_pdf_report(
    image_path,
    username,
    predicted_class,
    confidence,
    probabilities,
    recommendation,
    output_dir="reports"
):
    """Builds a PDF clinical screening report and returns the output path."""

    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = os.path.join(output_dir, f"report_{username}_{timestamp}.pdf")

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'TitleStyle', parent=styles['Title'], textColor=colors.HexColor("#1565C0")
    )
    subtitle_style = ParagraphStyle(
        'SubtitleStyle', parent=styles['Normal'], fontSize=11,
        textColor=colors.HexColor("#455A64"), spaceAfter=14
    )
    heading_style = ParagraphStyle(
        'HeadingStyle', parent=styles['Heading2'], textColor=colors.HexColor("#1565C0")
    )
    disclaimer_style = ParagraphStyle(
        'DisclaimerStyle', parent=styles['Normal'], fontSize=9,
        textColor=colors.HexColor("#78909C")
    )

    doc = SimpleDocTemplate(output_path, pagesize=letter,
                             topMargin=0.75 * inch, bottomMargin=0.75 * inch)
    story = []

    # Header
    story.append(Paragraph("RetinaVision AI", title_style))
    story.append(Paragraph("Clinical Screening Report", subtitle_style))
    story.append(HRFlowable(width="100%", color=colors.HexColor("#CFD8DC")))
    story.append(Spacer(1, 14))

    # Metadata
    meta_table = Table([
        ["Patient / User:", username],
        ["Date:", datetime.now().strftime("%Y-%m-%d %H:%M")],
        ["Source Image:", os.path.basename(image_path)],
    ], colWidths=[1.6 * inch, 4.5 * inch])
    meta_table.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor("#455A64")),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 16))

    # Retinal image
    try:
        img = RLImage(image_path, width=3 * inch, height=3 * inch)
        story.append(img)
        story.append(Spacer(1, 16))
    except Exception:
        pass  # skip image if it can't be embedded (e.g. unsupported format)

    # Diagnosis
    story.append(Paragraph("Diagnosis", heading_style))
    story.append(Paragraph(f"<b>{predicted_class}</b>", styles['Normal']))
    story.append(Paragraph(f"Confidence: <b>{confidence:.2f}%</b>", styles['Normal']))
    story.append(Spacer(1, 14))

    # Probability distribution table
    story.append(Paragraph("Probability Distribution", heading_style))
    prob_data = [["Class", "Probability"]]
    for cls, prob in zip(CLASSES, probabilities):
        prob_data.append([cls, f"{prob:.2f}%"])

    prob_table = Table(prob_data, colWidths=[3 * inch, 2 * inch])
    prob_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#1565C0")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CFD8DC")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F5F9FC")]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(prob_table)
    story.append(Spacer(1, 16))

    # Recommendation
    story.append(Paragraph("Recommendation", heading_style))
    story.append(Paragraph(recommendation, styles['Normal']))
    story.append(Spacer(1, 20))

    # Disclaimer
    story.append(HRFlowable(width="100%", color=colors.HexColor("#CFD8DC")))
    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "Disclaimer: This AI prediction is intended for screening purposes only. "
        "It is not a clinical diagnosis. Confirmation by a qualified ophthalmologist "
        "is recommended before any treatment decision.",
        disclaimer_style
    ))

    doc.build(story)
    return output_path


if __name__ == "__main__":
    # Quick manual test with dummy values
    if not os.path.exists("test_retina.jpg"):
        from PIL import Image as PILImage
        PILImage.new("RGB", (224, 224), color=(120, 60, 40)).save("test_retina.jpg")

    path = generate_pdf_report(
        image_path="test_retina.jpg",
        username="demo_user",
        predicted_class="Moderate",
        confidence=74.32,
        probabilities=[5.1, 10.2, 74.32, 8.9, 1.48],
        recommendation="Moderate diabetic retinopathy detected. Recommend ophthalmology referral within 4 weeks."
    )
    print(f"Saved to {path}")
