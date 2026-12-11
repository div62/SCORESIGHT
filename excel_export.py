from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.utils import get_column_letter
import os
def export_to_excel(students, student_file=None):
    """Export the current student list to an Excel file."""
    if not students:
        raise ValueError("No students available to export.")
    wb = Workbook()
    ws = wb.active
    ws.title = "Students"
    headers = ["Name", "Roll Number", "Subject", "Marks", "Grade"]
    ws.append(headers)
    header_fill = PatternFill(
        fill_type="solid",
        fgColor="2C3E50"
    )
    header_font = Font(
        bold=True,
        color="FFFFFF",
        size=12,
        name="Calibri"
    )
    header_alignment = Alignment(
        horizontal="center",
        vertical="center"
    )
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = header_alignment
    for student in students:
        ws.append([
            student["name"],
            student["rollno"],
            student["subject"],
            student["marks"],
            student["grade"]
        ]) 
    for column in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)
        for cell in column:
            if cell.value is not None:
                max_length = max(max_length, len(str(cell.value)))

        ws.column_dimensions[column_letter].width = max_length + 4

    ws.freeze_panes = "A2"
    if student_file:
        excel_file = os.path.splitext(student_file)[0] + ".xlsx"
    else:
        excel_file = "students.xlsx"
    wb.save(excel_file)
    return excel_file