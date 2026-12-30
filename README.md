# Employee Management System

## Project Type

**Personal Desktop Application Development Project**

**Status:** Completed | Implemented & Functionally Tested

## Project Overview

Employee Management System is a Python desktop application developed using Tkinter and SQLite.

The application provides a graphical user interface for managing employee records, including adding, searching, updating, deleting, and displaying employee information.

It also includes reporting functionality to summarize workforce statistics and salary information.

The project demonstrates practical skills in Python programming, database management, graphical user interface development, and application testing.

## Technologies Used

- Python 3
- Tkinter
- SQLite
- SQL
- ttk.Treeview
- Visual Studio Code

## Project Objectives

- Develop a desktop application for managing employee information.
- Implement Create, Read, Update, and Delete (CRUD) operations.
- Store employee records in a SQLite database.
- Provide employee search functionality.
- Display employee records in a structured table.
- Generate workforce and salary statistics.
- Apply input validation and deletion confirmation.
- Test the application using a newly initialized database.

## Key Features

### 1. Add Employee

Allows users to add new employee records with the required information.

Input validation helps prevent invalid or incomplete records.

### 2. Search Employee

Users can search for an employee using their Employee ID.

The application retrieves the matching record and displays its details in the input fields.

### 3. Update Employee

Allows users to modify existing employee information, including department, position, and salary.

Changes are saved to the SQLite database.

### 4. Delete Employee

Allows users to delete an employee record.

A confirmation dialog is displayed before the deletion operation.

### 5. Clear Fields

Clears the input fields without modifying or deleting stored employee records.

### 6. View All Employees

Displays employee records in a scrollable table using ttk.Treeview.

### 7. Reports & Statistics

Provides summary information, including:

- Total number of employees
- Total salaries
- Average salary
- Employee count by department

## Database Design

The application uses SQLite to store employee information.

### Employees Table

| Field | Description |
|-------|-------------|
| Employee_ID | Unique employee identifier |
| Name | Employee full name |
| Department | Employee department |
| Position | Job position |
| Salary | Employee salary |
| Hire_Date | Employee hiring date |

The database supports employee record management through SQL queries.

Parameterized SQL queries are used for record lookups and updates.

### Database Initialization

The project includes a separate script:

`src/setup_database.py`

This script initializes the SQLite database and creates the required Employees table.

## Application Workflow

The application follows a database-driven workflow:

1. The user opens the Employee Management System.
2. The graphical interface displays employee management controls.
3. The user selects an operation such as Add, Search, Update, or Delete.
4. The application validates the provided information.
5. SQL queries interact with the SQLite database.
6. The application displays the result or an appropriate notification.
7. Users can view employee records and generate statistical reports.

## Screenshots & Evidence

The following screenshots demonstrate the application interface and reporting functionality.

### 1. Main Application Interface

![Employee Management System Main Window](screenshots/01_Main_Window.png)

The main interface includes employee information fields and controls for adding, searching, updating, deleting, clearing, viewing records, and opening reports.

### 2. All Employees View

![Employee Records Table](screenshots/02_All_Employees.png)

The employee records table displays employee IDs, names, departments, positions, salaries, and hire dates.

### 3. Reports & Statistics

![Employee Statistics and Department Breakdown](screenshots/03_Reports_Statistics.png)

The reports window displays employee count, total salaries, average salary, and employee counts by department.

## Testing & Validation

The application was tested to verify its main functionality.

| Test Case | Expected Result | Status |
|-----------|-----------------|--------|
| Add Employee | Save a new employee record | Passed |
| Search Employee | Retrieve employee details by ID | Passed |
| Update Employee | Save changes to an existing employee | Passed |
| Delete Employee | Delete a record after confirmation | Passed |
| Clear Fields | Clear input fields without deleting data | Passed |
| View All Employees | Display stored employee records | Passed |
| Reports & Statistics | Calculate employee and salary statistics | Passed |
| Clean Installation | Initialize a new database and run the application | Passed |
| Database Independence | Keep original and test databases separate | Passed |

### Reports Validation

A documented test using two employee records produced:

| Metric | Result |
|--------|--------|
| Total Employees | 2 |
| Total Salaries | 18,500 |
| Average Salary | 9,250 |

These values represent test data and are not actual organizational employee statistics.

## Challenges & Solutions

### 1. Employee Record Display

**Challenge:** Early testing identified issues with displaying employee records.

**Solution:** Improved the record retrieval and display functionality.

### 2. Interface Layout

**Challenge:** Some buttons were not fully visible when the application window was too small.

**Solution:** Refined the interface layout to improve accessibility and usability.

### 3. Data Validation

**Challenge:** Invalid salary or date values could affect record quality.

**Solution:** Added input validation for salary and date fields.

### 4. Safe Record Deletion

**Challenge:** Accidental deletion could remove employee information.

**Solution:** Added a confirmation dialog before deleting records.

### 5. Database Setup

**Challenge:** The application required a reliable way to initialize its database.

**Solution:** Created a separate database initialization script to support clean installation and testing.

## Repository Structure

```text
Employee-Management-System/
|
|-- README.md
|
|-- src/
|   |-- main.py
|   |-- setup_database.py
|
|-- documentation/
|   |-- Employee_Management_System.pdf
|
|-- screenshots/
    |-- 01_Main_Window.png
    |-- 02_All_Employees.png
    |-- 03_Reports_Statistics.png
```

## Project Files

### Application Source Code

[main.py](src/main.py)

Contains the Tkinter graphical interface and employee management functionality.

### Database Setup Script

[setup_database.py](src/setup_database.py)

Initializes the SQLite database and creates the required table.

### Project Documentation

[Employee Management System Report](documentation/Employee_Management_System.pdf)

Contains project documentation, implementation details, and testing information.

### Screenshots

[Screenshots Folder](screenshots/)

Contains visual evidence of the application interface and reports.

## How to Run the Application

### Requirements

- Python 3
- Tkinter
- SQLite

Tkinter and SQLite are commonly included with standard Python installations.

### Installation

1. Download or clone the repository.

2. Open the project folder.

3. Open a terminal or command prompt.

4. Navigate to the source directory:

```bash
cd src
```

5. Initialize the database:

```bash
python setup_database.py
```

6. Start the application:

```bash
python main.py
```

7. Use the graphical interface to manage employee records.

> Note: The application requires a writable location for its SQLite database. Run the setup script before launching the application on a clean installation.

## Project Outcomes

- Developed a functional employee management desktop application.
- Implemented CRUD operations using Python and SQLite.
- Created a graphical interface using Tkinter.
- Applied SQL queries for employee record management.
- Implemented employee search and tabular record display.
- Developed workforce and salary reporting functionality.
- Improved application usability through interface refinements.
- Applied input validation and deletion confirmation.
- Tested the application using a newly initialized database.
- Gained practical experience in desktop application development and database integration.

## Project Limitations

- The application is designed as a desktop solution.
- SQLite is used for local database storage.
- The project demonstrates employee record management rather than a complete enterprise HR management platform.
- The documented tests use sample employee records.
- Multi-user access and enterprise authentication are outside the documented project scope.

## Skills Demonstrated

- Python Programming
- Desktop Application Development
- Tkinter GUI Development
- SQLite Database Management
- SQL Queries
- CRUD Operations
- Data Validation
- Application Testing
- Debugging
- Reporting & Statistics

## Project Status

**Completed | Python Desktop Application Project**

## Author

**Mohammed Sumaili**

GitHub: https://github.com/MohammedSumaili-beep

*Developed as a personal application development portfolio project.*
