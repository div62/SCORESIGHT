from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Spacer, Paragraph
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from datetime import datetime


def export_to_pdf(students, filename="students_report.pdf"):

    if not students:
        raise ValueError("No student data available.")

    pdf = SimpleDocTemplate(filename)
    elements = []

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER
    title_style.textColor = colors.HexColor("#1F3A5F")

    subtitle_style = styles["Heading2"]
    subtitle_style.alignment = TA_CENTER
    subtitle_style.textColor = colors.HexColor("#6B7280")

    elements.append(
        Paragraph("STUDENT MANAGEMENT SYSTEM", title_style)
    )

    elements.append(
        Paragraph("Student Performance Report", subtitle_style)
    )

    # Report Summary
    marks_list = [float(s["marks"]) for s in students]

    total_students = len(students)
    average_marks = sum(marks_list) / total_students
    highest_marks = max(marks_list)
    lowest_marks = min(marks_list)

    passed = sum(1 for m in marks_list if m >= 50)
    failed = total_students - passed

    elements.append(Spacer(1, 15))

    elements.append(
        Paragraph("REPORT SUMMARY", styles["Heading2"])
    )

    summary_data = [
        ["Total Students", "Average Marks", "Highest Marks"],
        [str(total_students), f"{average_marks:.2f}", str(highest_marks)],
        ["Lowest Marks", "Passed", "Failed"],
        [str(lowest_marks), str(passed), str(failed)]
    ]

    summary_table = Table(summary_data, colWidths=[150, 150, 150])

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), "#EAF0F6"),
        ("BACKGROUND", (0, 2), (-1, 2), "#EAF0F6"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.5, "#E5E7EB"),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8)
    ]))

    elements.append(summary_table)
    elements.append(Spacer(1, 20))

    # Top Performer
    top_student = max(
        students,
        key=lambda s: float(s["marks"])
    )

    elements.append(
        Paragraph("TOP PERFORMER", styles["Heading2"])
    )

    top_data = [
        ["Name", "Subject", "Marks", "Grade"],
        [
            top_student["name"],
            top_student["subject"],
            str(top_student["marks"]),
            top_student["grade"]
        ]
    ]

    top_table = Table(top_data, colWidths=[150, 150, 75, 75])

    top_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), "#EAF0F6"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.5, "#D1D5DB")
    ]))

    elements.append(top_table)
    elements.append(Spacer(1, 20))

    # Student Records
    data = [
        ["Roll No", "Name", "Subject", "Marks", "Grade"]
    ]

    for student in students:
        data.append([
            student["rollno"],
            student["name"],
            student["subject"],
            student["marks"],
            student["grade"]
        ])

    table = Table(data)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), "#1F3A5F"),
        ("TEXTCOLOR", (0, 0), (-1, 0), "#FFFFFF"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.3, "#E5E7EB"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         ["#FFFFFF", "#F8FAFC"])
    ]))

    elements.append(table)

    # Date and Time
    now = datetime.now().strftime("%d %B %Y | %I:%M %p")

    date_style = styles["Normal"]
    date_style.alignment = TA_CENTER
    date_style.fontSize = 9

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(f"Generated on: {now}", date_style)
    )

    pdf.build(elements)

    return filename