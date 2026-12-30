import sqlite3
from pathlib import Path

# Project database path
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_DIR = BASE_DIR / "Database"
DATABASE_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DATABASE_DIR / "employees.db"

# Create database and table
with sqlite3.connect(DB_PATH) as conn:

    conn.execute("""
        CREATE TABLE IF NOT EXISTS Employees (
            Employee_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT NOT NULL,
            Department TEXT NOT NULL,
            Position TEXT NOT NULL,
            Salary REAL NOT NULL,
            Hire_Date TEXT NOT NULL
        )
    """)

print("Database setup completed successfully!")