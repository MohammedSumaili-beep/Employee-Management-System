import tkinter as tk
import sqlite3

from pathlib import Path
from datetime import datetime
from tkinter import messagebox
from tkinter import ttk

DB_PATH = (
    Path(__file__).resolve().parent.parent
    / "Database"
    / "employees.db"
)


# Main Window
root = tk.Tk()

root.title("Employee Management System")
root.geometry("800x780")

# Title
title_label = tk.Label(
    root,
    text="Employee Management System",
    font=("Arial", 18, "bold")
)

title_label.pack(pady=20)

# Employee ID
tk.Label(root, text="Employee ID").pack()
employee_id_entry = tk.Entry(root)
employee_id_entry.pack()

# Name
tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

# Department
tk.Label(root, text="Department").pack()
department_entry = tk.Entry(root)
department_entry.pack()

# Position
tk.Label(root, text="Position").pack()
position_entry = tk.Entry(root)
position_entry.pack()

# Salary
tk.Label(root, text="Salary").pack()
salary_entry = tk.Entry(root)
salary_entry.pack()

# Hire Date
tk.Label(root, text="Hire Date").pack()
hire_date_entry = tk.Entry(root)
hire_date_entry.pack()


# Alignment Helpers (Arabic RTL / English LTR)
def contains_arabic(text: str) -> bool:
    return any("\u0600" <= ch <= "\u06FF" or "\u0750" <= ch <= "\u077F" for ch in text)


def sync_entry_alignment(entry: tk.Entry, event=None) -> None:
    value = entry.get().strip()
    entry.config(justify="right" if contains_arabic(value) else "left")


TEXT_ENTRIES = (name_entry, department_entry, position_entry)


# Add Employee Function
def add_employee():
    name = name_entry.get().strip()
    department = department_entry.get().strip()
    position = position_entry.get().strip()
    salary = salary_entry.get().strip()
    hire_date = hire_date_entry.get().strip()

    if not all([name, department, position, salary, hire_date]):
        messagebox.showwarning(
            "Missing Data",
            "Please fill in all fields."
        )
        return

    try:
        salary = float(salary)
        if salary < 0:
            raise ValueError

        datetime.strptime(hire_date, "%Y-%m-%d")

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Enter a valid salary and date (YYYY-MM-DD)."
        )
        return

    try:
        with sqlite3.connect(DB_PATH) as db:
            cursor = db.execute("""
                INSERT INTO Employees
                (Name, Department, Position, Salary, Hire_Date)
                VALUES (?, ?, ?, ?, ?)
            """, (name, department, position, salary, hire_date))

            employee_id = cursor.lastrowid

        employee_id_entry.delete(0, tk.END)
        employee_id_entry.insert(0, str(employee_id))

        messagebox.showinfo(
            "Success",
            "Employee added successfully!"
        )

    except sqlite3.Error as error:
        messagebox.showerror("Database Error", str(error))


# Search Employee Function
def search_employee():

    employee_id = employee_id_entry.get().strip()

    if not employee_id.isdigit():
        messagebox.showwarning(
            "Invalid ID",
            "Please enter a valid Employee ID."
        )
        return

    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.execute("""
                SELECT * FROM Employees
                WHERE Employee_ID = ?
            """, (int(employee_id),))

            employee = cursor.fetchone()

        if employee is None:
            messagebox.showinfo(
                "Not Found",
                "Employee not found."
            )
            return

        entries = [
            name_entry,
            department_entry,
            position_entry,
            salary_entry,
            hire_date_entry
        ]

        for entry, value in zip(entries, employee[1:]):
            entry.delete(0, tk.END)
            entry.insert(0, str(value))
            if entry in TEXT_ENTRIES:
                sync_entry_alignment(entry)

        messagebox.showinfo(
            "Success",
            "Employee found successfully!"
        )

    except sqlite3.Error as error:
        messagebox.showerror(
            "Database Error",
            str(error)
        )


# Update Employee Function
def update_employee():

    employee_id = employee_id_entry.get().strip()
    name = name_entry.get().strip()
    department = department_entry.get().strip()
    position = position_entry.get().strip()
    salary = salary_entry.get().strip()
    hire_date = hire_date_entry.get().strip()

    if not employee_id.isdigit() or int(employee_id) <= 0:
        messagebox.showwarning(
            "Invalid ID",
            "Please enter a valid Employee ID."
        )
        return

    if not all([name, department, position, salary, hire_date]):
        messagebox.showwarning(
            "Missing Data",
            "Please fill in all fields."
        )
        return

    try:
        salary = float(salary)

        if not 0 <= salary < float("inf"):
            raise ValueError

        datetime.strptime(hire_date, "%Y-%m-%d")

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Enter a valid salary and date (YYYY-MM-DD)."
        )
        return

    try:
        with sqlite3.connect(DB_PATH) as conn:

            cursor = conn.execute("""
                UPDATE Employees
                SET Name = ?,
                    Department = ?,
                    Position = ?,
                    Salary = ?,
                    Hire_Date = ?
                WHERE Employee_ID = ?
            """, (
                name,
                department,
                position,
                salary,
                hire_date,
                int(employee_id)
            ))

            updated_rows = cursor.rowcount

        if updated_rows == 0:
            messagebox.showinfo(
                "Not Found",
                "Employee not found."
            )
            return

        messagebox.showinfo(
            "Success",
            "Employee updated successfully!"
        )

    except sqlite3.Error as error:
        messagebox.showerror(
            "Database Error",
            str(error)
        )


# Delete Employee Function
def delete_employee():

    employee_id = employee_id_entry.get().strip()

    # Validate Employee ID
    if not employee_id.isdigit() or int(employee_id) <= 0:
        messagebox.showwarning(
            "Invalid ID",
            "Please enter a valid Employee ID."
        )
        return

    try:
        with sqlite3.connect(DB_PATH) as conn:

            # Check if employee exists
            employee = conn.execute("""
                SELECT Name FROM Employees
                WHERE Employee_ID = ?
            """, (int(employee_id),)).fetchone()

            if employee is None:
                messagebox.showinfo(
                    "Not Found",
                    "Employee not found."
                )
                return

            # Confirm deletion
            confirm = messagebox.askyesno(
                "Confirm Delete",
                f"Are you sure you want to delete {employee[0]}?"
            )

            if not confirm:
                return

            # Delete employee
            cursor = conn.execute("""
                DELETE FROM Employees
                WHERE Employee_ID = ?
            """, (int(employee_id),))

            deleted_rows = cursor.rowcount

        if deleted_rows == 0:
            messagebox.showinfo(
                "Not Found",
                "Employee not found."
            )
            return

        # Clear all fields
        clear_fields()

        messagebox.showinfo(
            "Success",
            "Employee deleted successfully!"
        )

    except sqlite3.Error as error:
        messagebox.showerror(
            "Database Error",
            str(error)
        )


# Clear Fields Function
def clear_fields():

    entries = [
        employee_id_entry,
        name_entry,
        department_entry,
        position_entry,
        salary_entry,
        hire_date_entry
    ]

    for entry in entries:
        entry.delete(0, tk.END)
        if entry in TEXT_ENTRIES:
            entry.config(justify="left")


# View All Employees Function
def view_all_employees():

    try:
        # Fetch employees from database
        with sqlite3.connect(DB_PATH) as conn:

            cursor = conn.execute("""
                SELECT
                    Employee_ID,
                    Name,
                    Department,
                    Position,
                    Salary,
                    Hire_Date
                FROM Employees
                ORDER BY Employee_ID
            """)

            employees = cursor.fetchall()

        # Create new window
        view_window = tk.Toplevel(root)
        view_window.configure(bg="#F4F7FB")
        view_window.title("All Employees")
        view_window.geometry("950x450")

        # Window title
        tk.Label(
            view_window,
            text="All Employees",
            font=("Segoe UI", 16, "bold")
        ).pack(pady=15)

        # Create table frame
        table_frame = tk.Frame(view_window)
        table_frame.pack(
            fill=tk.BOTH,
            expand=True,
            padx=15,
            pady=10
        )

        # Define columns
        columns = (
            "Employee ID",
            "Name",
            "Department",
            "Position",
            "Salary",
            "Hire Date"
        )

        # Create Treeview
        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        # Configure columns
        for column in columns:

            tree.heading(
                column,
                text=column
            )

            tree.column(
                column,
                width=140,
                anchor=tk.CENTER
            )

        # Add vertical scrollbar
        scrollbar = ttk.Scrollbar(
            table_frame,
            orient=tk.VERTICAL,
            command=tree.yview
        )

        tree.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(
            side=tk.RIGHT,
            fill=tk.Y
        )

        tree.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        # Insert employee records
        for employee in employees:

            tree.insert(
                "",
                tk.END,
                values=employee
            )

        # Display total employees
        tk.Label(
            view_window,
            text=f"Total Employees: {len(employees)}",
            font=("Arial", 11, "bold")
        ).pack(pady=10)

        # Style labels
        for widget in view_window.winfo_children():
            if isinstance(widget, tk.Label):
                widget.config(
                    bg="#F4F7FB",
                    fg="#1E3A5F"
                )

    except sqlite3.Error as error:

        messagebox.showerror(
            "Database Error",
            str(error)
        )


# Reports and Statistics Function
def show_reports():

    try:
        with sqlite3.connect(DB_PATH) as conn:

            # General statistics
            cursor = conn.execute("""
                SELECT
                    COUNT(*),
                    COALESCE(SUM(Salary), 0),
                    COALESCE(AVG(Salary), 0)
                FROM Employees
            """)

            total_employees, total_salaries, average_salary = cursor.fetchone()

            # Employees by department
            cursor = conn.execute("""
                SELECT
                    Department,
                    COUNT(*)
                FROM Employees
                GROUP BY Department
                ORDER BY Department
            """)

            departments = cursor.fetchall()

        # Create Reports Window
        reports_window = tk.Toplevel(root)
        reports_window.configure(bg="#F4F7FB")
        reports_window.title("Reports & Statistics")
        reports_window.geometry("650x600")

        # Title
        tk.Label(
            reports_window,
            text="Employee Reports & Statistics",
            font=("Segoe UI", 17, "bold")
        ).pack(pady=20)

        # Total Employees
        tk.Label(
            reports_window,
            text=f"Total Employees: {total_employees}",
            font=("Arial", 12)
        ).pack(pady=8)

        # Total Salaries
        tk.Label(
            reports_window,
            text=f"Total Salaries: {total_salaries:,.2f}",
            font=("Arial", 12)
        ).pack(pady=8)

        # Average Salary
        tk.Label(
            reports_window,
            text=f"Average Salary: {average_salary:,.2f}",
            font=("Arial", 12)
        ).pack(pady=8)

        # Department title
        tk.Label(
            reports_window,
            text="Employees by Department",
            font=("Arial", 13, "bold")
        ).pack(pady=15)

        # Department table
        columns = ("Department", "Employees")

        department_tree = ttk.Treeview(
            reports_window,
            columns=columns,
            show="headings",
            height=6
        )

        department_tree.heading(
            "Department",
            text="Department"
        )

        department_tree.heading(
            "Employees",
            text="Employees"
        )

        department_tree.column(
            "Department",
            width=250,
            anchor=tk.CENTER
        )

        department_tree.column(
            "Employees",
            width=150,
            anchor=tk.CENTER
        )

        # Insert department data
        for department in departments:

            department_tree.insert(
                "",
                tk.END,
                values=department
            )

        department_tree.pack(
            pady=10,
            padx=20,
            fill=tk.BOTH,
            expand=True
        )

        # Close button
        tk.Button(
            reports_window,
            text="Close",
            width=15,
            font=("Segoe UI", 10, "bold"),
            bg="#2563EB",
            fg="white",
            activebackground="#1E3A5F",
            activeforeground="white",
            relief="flat",
            padx=10,
            pady=5,
            command=reports_window.destroy
        ).pack(pady=12)

        # Style labels in Reports window
        for widget in reports_window.winfo_children():
            if isinstance(widget, tk.Label):
                widget.config(
                    bg="#F4F7FB",
                    fg="#1E3A5F"
                )

    except sqlite3.Error as error:
        messagebox.showerror(
            "Database Error",
            str(error)
        )


# Buttons

tk.Button(
    root,
    text="Add Employee",
    width=20,
    command=add_employee
).pack(pady=5)

tk.Button(
    root,
    text="Search Employee",
    width=20,
    command=search_employee
).pack(pady=5)

tk.Button(
    root,
    text="Update Employee",
    width=20,
    command=update_employee
).pack(pady=5)

tk.Button(
    root,
    text="Delete Employee",
    width=20,
    command=delete_employee
).pack(pady=5)

tk.Button(
    root,
    text="Clear Fields",
    width=20,
    command=clear_fields
).pack(pady=5)

tk.Button(
    root,
    text="View All Employees",
    width=20,
    command=view_all_employees
).pack(pady=5)

tk.Button(
    root,
    text="Reports & Statistics",
    width=20,
    command=show_reports
).pack(pady=5)


# Main Window Styling
def style_main_window():

    # Colors
    background = "#F4F7FB"
    primary = "#1E3A5F"
    secondary = "#2563EB"

    root.configure(bg=background)

    # Style widgets
    for widget in root.winfo_children():

        if isinstance(widget, tk.Label):

            widget.config(
                bg=background,
                fg=primary,
                font=("Segoe UI", 10)
            )

        elif isinstance(widget, tk.Entry):

            widget.config(
                font=("Segoe UI", 11),
                bg="white",
                fg="#111827",
                relief="solid",
                bd=1
            )

        elif isinstance(widget, tk.Button):

            widget.config(
                font=("Segoe UI", 10, "bold"),
                bg=secondary,
                fg="white",
                activebackground=primary,
                activeforeground="white",
                relief="flat",
                cursor="hand2",
                padx=10,
                pady=4
            )

    # Restore title formatting
    title_label.config(
        font=("Segoe UI", 22, "bold"),
        fg=primary,
        bg=background
    )


style_main_window()

for entry in TEXT_ENTRIES:
    entry.bind("<KeyRelease>", lambda event, widget=entry: sync_entry_alignment(widget, event))
    entry.bind("<FocusOut>", lambda event, widget=entry: sync_entry_alignment(widget, event))

# Table Styling
style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    background="white",
    foreground="#1E3A5F",
    rowheight=28,
    font=("Segoe UI", 10)
)

style.configure(
    "Treeview.Heading",
    background="#2563EB",
    foreground="white",
    font=("Segoe UI", 10, "bold")
)

style.map(
    "Treeview",
    background=[("selected", "#BFDBFE")],
    foreground=[("selected", "#111827")]
)

root.mainloop()