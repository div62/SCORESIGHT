import csv
import os
import customtkinter as ctk
from tkinter import messagebox, ttk
from config import (
    CSV_COLUMNS,
    PASSING_MARKS,
    GRADE_A_PLUS,
    GRADE_A,
    GRADE_B,
    GRADE_C,
    GRADE_D
)
BG = "#F1F5F9"         
SIDEBAR = "#FFFFFF"     
CARD = "#FFFFFF"        
PRIMARY = "#1E3A8A"  
ACCENT = "#60A5FA"    

TEXT = "#172554"       
MUTED = "#64748B"      

GREEN = "#16A34A"       
RED = "#E05252"         

BORDER = "#DCE4EF"     
class StudentApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.title("SMS-studenthub")
        self.geometry("1200x750")
        self.minsize(1050, 650)
        self.configure(fg_color=BG)

        base_dir = os.path.dirname(os.path.abspath(__file__))

        self.student_file = os.path.join(base_dir, "student.csv")
        self.counter_file = os.path.join(base_dir, "last_rollno.txt")

        self.csv_fieldnames = CSV_COLUMNS.copy()
        self.current_students = []
        self.tree = None

        self.create_sidebar()
        self.show_dashboard()
    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0,
            fg_color=SIDEBAR
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # BRAND
        ctk.CTkLabel(
            self.sidebar,
            text="👩🏻‍🎓S M S",
            font=("Arial", 27, "bold"),
            text_color=PRIMARY
        ).pack(pady=(35, 5))

        ctk.CTkLabel(
            self.sidebar,
            text="YOUR LITTLE STUDENT HUB ♡",
            font=("Arial", 10, "bold"),
            text_color=MUTED
        ).pack(pady=(0, 40))

        # MENU
        ctk.CTkLabel(
            self.sidebar,
            text="LET'S GO ✨",
            font=("Arial", 12, "bold"),
            text_color=MUTED
        ).pack(anchor="w", padx=22, pady=(0, 12))

        buttons = [
            ("🏠   Home", self.show_dashboard),
            ("🎓   My Students", self.show_students),
            ("➕   Add Someone", self.show_add_student),
            ("🔎   Find Student", self.show_search),
            ("📊   Insights", self.show_analytics),
            ("📁   My Reports", self.show_reports)
        ]

        for name, command in buttons:

            ctk.CTkButton(
                self.sidebar,
                text=name,
                height=48,
                anchor="w",
                corner_radius=12,
                fg_color="transparent",
                hover_color="#F1EAFE",
                text_color=TEXT,
                font=("Arial", 14, "bold"),
                command=command
            ).pack(fill="x", padx=15, pady=5)

        # BOTTOM MESSAGE
        ctk.CTkLabel(
            self.sidebar,
            text="YOU'RE DOING GREAT! 💗",
            font=("Arial", 11, "bold"),
            text_color=PRIMARY
        ).pack(side="bottom", pady=(0, 8))

        ctk.CTkButton(
            self.sidebar,
            text="→  Bye for now",
            height=42,
            corner_radius=12,
            fg_color="#FFF0F3",
            hover_color="#FFE0E8",
            text_color=RED,
            font=("Arial", 13, "bold"),
            command=self.destroy
        ).pack(side="bottom", fill="x", padx=15, pady=12)
    def clear_main(self):
        if hasattr(self, "main_frame"):
            self.main_frame.destroy()
        self.tree = None
        self.main_frame = ctk.CTkFrame(
            self,
            fg_color=BG,
            corner_radius=0
        )
        self.main_frame.pack(
            side="right",
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )
    def page_title(self, title, subtitle=""):
        ctk.CTkLabel(
            self.main_frame,
            text=title,
            font=("Arial", 28, "bold"),
            text_color=TEXT
        ).pack(anchor="w", pady=(5, 3))
        if subtitle:
            ctk.CTkLabel(
                self.main_frame,
                text=subtitle,
                font=("Arial", 13),
                text_color=MUTED
            ).pack(anchor="w", pady=(0, 20))
    def calculate_grade(self, marks):
        if marks >= GRADE_A_PLUS:
            return "A+"
        elif marks >= GRADE_A:
            return "A"
        elif marks >= GRADE_B:
            return "B"
        elif marks >= GRADE_C:
            return "C"
        elif marks >= GRADE_D:
            return "D"
        elif marks >= PASSING_MARKS:
            return "E"
        return "Fail"
    def load_students(self):
        students = []
        if not os.path.exists(self.student_file):
            self.csv_fieldnames = CSV_COLUMNS.copy()
            return students
        try:
            with open(
                self.student_file, "r",
                newline="",
                encoding="utf-8"
            ) as file:
                reader = csv.DictReader(file)
                if reader.fieldnames:
                    if set(reader.fieldnames) != set(CSV_COLUMNS):
                        messagebox.showerror(
                            "CSV Error",
                            "Your CSV columns do not match config.py."
                        )
                        return []
                    self.csv_fieldnames = reader.fieldnames
                for row in reader:
                    try:
                        row["marks"] = float(row["marks"])
                        students.append(row)
                    except (ValueError, KeyError, TypeError):
                        continue
        except OSError as error:
            messagebox.showerror("File Error", str(error))
        self.current_students = students
        return students
    def save_students(self, students):
        try:
            with open(
                self.student_file,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:
                writer = csv.DictWriter(
                    file,
                    fieldnames=self.csv_fieldnames
                )
                writer.writeheader()
                for student in students:
                    writer.writerow(student)
            self.current_students = students
            return True
        except OSError as error:
            messagebox.showerror("Save Error", str(error))
            return False
    def get_next_rollno(self):
        students = self.load_students()
        existing_numbers = []
        for student in students:
            try:
                existing_numbers.append(int(student["rollno"]))
            except (ValueError, KeyError, TypeError):
                continue
        highest_existing = max(existing_numbers, default=0)
        last_used = 0
        if os.path.exists(self.counter_file):
            try:
                with open(
                    self.counter_file,
                    "r",
                    encoding="utf-8"
                ) as file:
                    last_used = int(file.read().strip() or 0)
            except (ValueError, OSError):
                last_used = 0
        return str(max(highest_existing, last_used) + 1)
    def update_rollno_counter(self, rollno):
        try:
            with open(
                self.counter_file,
                "w",
                encoding="utf-8"
            ) as file:
                file.write(str(rollno))
        except OSError as error:
            messagebox.showerror("Counter Error", str(error))
    def show_dashboard(self):
        self.clear_main()
        self.page_title(
            "Dashboard",
            "Welcome to Student Management System"
        )
        students = self.load_students()
        total = len(students)
        passed = sum(
            1 for s in students
            if float(s["marks"]) >= PASSING_MARKS
        )
        failed = total - passed
        average = (
            sum(float(s["marks"]) for s in students) / total
            if total else 0
        )
        cards = [
            ("Total Students", total, PRIMARY),
            ("Passed Students", passed, GREEN),
            ("Failed Students", failed, RED),
            ("Average Marks", f"{average:.2f}", ACCENT)
        ]
        card_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )
        card_frame.pack(fill="x", pady=15)
        for title, value, color in cards:
            card = ctk.CTkFrame(
                card_frame,
                fg_color=CARD,
                corner_radius=12,
                border_width=1,
                border_color="#E2E8F0"
            )
            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=7,
                ipady=15
            )
            ctk.CTkLabel(
                card,
                text=title,
                text_color=MUTED,
                font=("Arial", 13)
            ).pack(pady=(15, 5))

            ctk.CTkLabel(
                card,
                text=str(value),
                text_color=color,
                font=("Arial", 27, "bold")
            ).pack(pady=(0, 15))

        ctk.CTkLabel(
            self.main_frame,
            text="Recent Students",
            font=("Arial", 20, "bold"),
            text_color=TEXT
        ).pack(anchor="w", pady=(25, 10))

        self.create_student_table(
            students[-5:],
            height=8
        )
    def create_student_table(self, students, height=15):
        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Treeview",
            background="#FFFFFF",
            foreground=TEXT,
            rowheight=35,
            fieldbackground="#FFFFFF",
            font=("Arial", 11)
        )
        style.configure(
            "Treeview.Heading",
            background="#E2E8F0",
            foreground=TEXT,
            font=("Arial", 11, "bold"),
            relief="flat"
        )
        style.map(
            "Treeview",
            background=[("selected", "#C7D2FE")],
            foreground=[("selected", TEXT)]
        )
        columns = (
            "rollno",
            "name",
            "subject",
            "marks",
            "grade"
        )
        table_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color=CARD,
            corner_radius=10
        )
        table_frame.pack(fill="both", expand=True, pady=10)

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=height
        )
        headings = {
            "rollno": "Roll Number",
            "name": "Student Name",
            "subject": "Subject",
            "marks": "Marks",
            "grade": "Grade"
        }
        widths = {
            "rollno": 110,
            "name": 200,
            "subject": 180,
            "marks": 100,
            "grade": 100
        }
        for column in columns:
            self.tree.heading(
                column,
                text=headings[column]
            )
            self.tree.column(
                column,
                width=widths[column],
                anchor="center"
            )
        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )
        scrollbar.pack(
            side="right",
            fill="y",
            pady=10
        )
        for student in students:
            self.tree.insert(
                "",
                "end",
                values=(
                    student["rollno"],
                    student["name"],
                    student["subject"],
                    student["marks"],
                    student["grade"]
                )
            )
    def show_students(self):
        self.clear_main()
        self.page_title("Students", "View and manage student records")
        students = self.load_students()
        self.create_student_table(students)
        button_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )
        button_frame.pack(fill="x", pady=10)
        ctk.CTkButton(
            button_frame,
            text="Add Student",
            fg_color=PRIMARY,
            command=self.show_add_student
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Update Selected",
            fg_color=ACCENT,
            command=self.update_selected
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Delete Selected",
            fg_color=RED,
            command=self.delete_selected
        ).pack(side="left", padx=5)

    def show_add_student(self):
        self.show_student_form()

    def show_student_form(self, existing=None):
        self.clear_main()

        editing = existing is not None

        self.page_title(
            "Update Student" if editing else "Add Student",
            "Enter student information below"
        )
        form = ctk.CTkFrame(
            self.main_frame,
            fg_color=CARD,
            corner_radius=12
        )
        form.pack(fill="x", padx=20, pady=15)

        fields = [
            ("Roll Number", "rollno"),
            ("Student Name", "name"),
            ("Subject", "subject"),
            ("Marks (0–100)", "marks")
        ]
        entries = {}
        for label, key in fields:
            ctk.CTkLabel(
                form,
                text=label,
                text_color=TEXT,
                font=("Arial", 13, "bold")
            ).pack(anchor="w", padx=30, pady=(15, 5))
            entry = ctk.CTkEntry(
                form,
                height=40,
                width=400,
                placeholder_text=label
            )
            entry.pack(anchor="w", padx=30)
            entries[key] = entry

            if key == "rollno":
                rollno = (
                    str(existing["rollno"])
                    if editing
                    else self.get_next_rollno()
                )

                entry.insert(0, rollno)
                entry.configure(state="disabled")

            elif editing:
                entry.insert(0, str(existing[key]))
        def save_student():
            name = entries["name"].get().strip()
            subject = entries["subject"].get().strip()
            marks_text = entries["marks"].get().strip()
            rollno = entries["rollno"].get().strip()

            if not name or not subject or not marks_text:
                messagebox.showwarning(
                    "Missing Information",
                    "Please fill all fields."
                )
                return
            try:
                marks = float(marks_text)

                if not 0 <= marks <= 100:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Invalid Marks",
                    "Marks must be between 0 and 100."
                )
                return
            students = self.load_students()
            if editing:
                for student in students:
                    if student["rollno"] == rollno:
                        student["name"] = name
                        student["subject"] = subject
                        student["marks"] = marks
                        student["grade"] = self.calculate_grade(marks)
                        break
            else:
                if any(
                    str(s["rollno"]) == rollno
                    for s in students
                ):
                    messagebox.showerror(
                        "Duplicate Roll Number",
                        "This roll number already exists."
                    )
                    return
                new_student = {
                    "rollno": rollno,
                    "name": name,
                    "subject": subject,
                    "marks": marks,
                    "grade": self.calculate_grade(marks)
                }
                students.append(new_student)
            if self.save_students(students):
                if not editing:
                    self.update_rollno_counter(rollno)
                messagebox.showinfo(
                    "Success",
                    "Student record saved successfully!"
                )
                self.show_students()
        ctk.CTkButton(
            form,
            text="Update Student" if editing else "Save Student",
            height=42,
            width=180,
            fg_color=PRIMARY,
            command=save_student
        ).pack(anchor="w", padx=30, pady=25)
    def get_selected_student(self):
        if self.tree is None:
            return None
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a student first."
            )
            return None
        values = self.tree.item(selected[0], "values")
        students = self.load_students()
        for student in students:
            if str(student["rollno"]) == str(values[0]):
                return student
        return None
    def update_selected(self):
        student = self.get_selected_student()
        if student:
            self.show_student_form(student)
    def delete_selected(self):
        student = self.get_selected_student()
        if not student:
            return
        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Delete {student['name']}?"
        )
        if not confirm:
            return
        students = self.load_students()
        students = [
            s for s in students
            if str(s["rollno"]) != str(student["rollno"])
        ]
        if self.save_students(students):
            if len(students) == 0:
                self.update_rollno_counter(0)
            messagebox.showinfo(
                "Deleted",
                "Student deleted successfully."
            )
            self.show_students()
    def show_search(self):
        self.clear_main()
        self.page_title("Search Students", "Search by name or roll number")
        search_entry = ctk.CTkEntry(
            self.main_frame,
            width=400,
            height=42,
            placeholder_text="Enter name or roll number"
        )
        search_entry.pack(anchor="w", pady=10)
        result_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )
        result_frame.pack(fill="both", expand=True)
        def search_students():
            query = search_entry.get().strip().lower()
            if not query:
                messagebox.showwarning(
                    "Search",
                    "Enter a name or roll number."
                )
                return
            for widget in result_frame.winfo_children():
                widget.destroy()
            students = self.load_students()
            results = [
                s for s in students
                if query in str(s["name"]).lower()
                or query in str(s["rollno"]).lower()
            ]
            if results:
                self.create_search_table(result_frame, results)
            else:
                ctk.CTkLabel(
                    result_frame,
                    text="No students found.",
                    text_color=RED,
                    font=("Arial", 16)
                ).pack(pady=20)

        ctk.CTkButton(
            self.main_frame,
            text="Search",
            fg_color=PRIMARY,
            command=search_students
        ).pack(anchor="w", pady=10)
    def create_search_table(self, parent, students):
        columns = ("rollno", "name", "subject", "marks", "grade")
        tree = ttk.Treeview(
            parent,
            columns=columns,
            show="headings",
            height=15
        )
        for column in columns:
            tree.heading(column, text=column.title())
            tree.column(column, anchor="center", width=150)
        tree.pack(fill="both", expand=True)
        for student in students:
            tree.insert(
                "",
                "end",
                values=(
                    student["rollno"],
                    student["name"],
                    student["subject"],
                    student["marks"],
                    student["grade"]
                )
            )
    def show_analytics(self):
        self.clear_main()
        self.page_title("Analytics", "Student performance overview")
        students = self.load_students()
        total = len(students)
        if total == 0:
            ctk.CTkLabel(
                self.main_frame,
                text="No student data available.",
                text_color=MUTED,
                font=("Arial", 16)
            ).pack(pady=30)
            return
        marks = [float(s["marks"]) for s in students]
        average = sum(marks) / total
        highest = max(marks)
        lowest = min(marks)
        passed = sum(
            1 for mark in marks
            if mark >= PASSING_MARKS
        )
        failed = total - passed
        statistics = [
            ("Total Students", total),
            ("Average Marks", f"{average:.2f}"),
            ("Highest Marks", highest),
            ("Lowest Marks", lowest),
            ("Passed", passed),
            ("Failed", failed)
        ]
        for title, value in statistics:
            card = ctk.CTkFrame(
                self.main_frame,
                fg_color=CARD,
                corner_radius=10
            )
            card.pack(fill="x", pady=6)
            ctk.CTkLabel(
                card,
                text=f"{title}:  {value}",
                font=("Arial", 16, "bold"),
                text_color=TEXT
            ).pack(anchor="w", padx=20, pady=15)

    def show_reports(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        self.clear_main()
        self.page_title("Reports", "Export student records")
        ctk.CTkLabel(
            self.main_frame,
            text="Generate student reports in Excel or PDF format.",
            font=("Arial", 15),
            text_color=MUTED
        ).pack(anchor="w", pady=10)

        def export_excel():
            try:
                from excel_export import export_to_excel

                students = self.load_students()

                if not students:
                    messagebox.showwarning(
                        "No Data",
                        "No student records to export."
                    )
                    return

                excel_file = export_to_excel(students)

                messagebox.showinfo(
                    "Success",
                    f"Excel report exported successfully!\n{excel_file}"
                )
            except Exception as error:
                messagebox.showerror(
                    "Export Error",
                    str(error)
                )

        ctk.CTkButton(
            self.main_frame,
            text="Export Excel",
            width=200,
            height=42,
            fg_color=GREEN,
            command=export_excel
        ).pack(anchor="w", pady=15)

        ctk.CTkButton(
            self.main_frame,
            text="Export PDF",
            width=200,
            height=42,
            fg_color="#C0392B",
            hover_color="#922B21",
            command=self.export_pdf
        ).pack(anchor="w", pady=15)

    def export_pdf(self):
        try:
            from pdf_export import export_to_pdf

            students = self.load_students()

            if not students:
                messagebox.showwarning(
                    "No Data",
                    "No student records to export."
                )
                return

            export_to_pdf(students)

            messagebox.showinfo(
                "Success",
                "PDF report exported successfully!"
            )

        except Exception as error:
            messagebox.showerror(
                "PDF Export Error",
                str(error)
            )


if __name__ == "__main__":
    app = StudentApp()
    app.mainloop()