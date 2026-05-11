# attendance_tracker.py

import sqlite3

# =========================
# DATABASE SETUP
# =========================
conn = sqlite3.connect("attendance.db")
cursor = conn.cursor()

# STUDENTS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
""")

# ATTENDANCE TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    date TEXT,
    status TEXT,
    FOREIGN KEY(student_id) REFERENCES students(id)
)
""")

conn.commit()

# =========================
# ADD STUDENT
# =========================
def add_student():
    name = input("Enter student name: ")

    cursor.execute("""
    INSERT INTO students (name)
    VALUES (?)
    """, (name,))

    conn.commit()

    print("Student added successfully!\n")

# =========================
# RECORD ATTENDANCE
# =========================
def record_attendance():

    student_id = input("Enter student ID: ")
    date = input("Enter date (YYYY-MM-DD): ")
    status = input("Enter status (Present/Absent): ")

    cursor.execute("""
    INSERT INTO attendance (student_id, date, status)
    VALUES (?, DATE(?), ?)
    """, (student_id, date, status))

    conn.commit()

    print("Attendance recorded successfully!\n")

# =========================
# VIEW ALL ATTENDANCE
# =========================
def view_attendance():

    cursor.execute("""
    SELECT attendance.id,
           students.name,
           attendance.date,
           attendance.status
    FROM attendance
    JOIN students
    ON attendance.student_id = students.id
    ORDER BY attendance.date
    """)

    records = cursor.fetchall()

    print("\n===== ATTENDANCE RECORDS =====")

    for row in records:
        print(f"""
Record ID : {row[0]}
Student   : {row[1]}
Date      : {row[2]}
Status    : {row[3]}
-----------------------------
""")

# =========================
# FILTER BY STUDENT
# =========================
def filter_by_student():

    student_id = input("Enter Student ID: ")

    cursor.execute("""
    SELECT students.name,
           attendance.date,
           attendance.status
    FROM attendance
    JOIN students
    ON attendance.student_id = students.id
    WHERE students.id = ?
    """, (student_id,))

    records = cursor.fetchall()

    print("\n===== FILTERED BY STUDENT =====")

    for row in records:
        print(f"""
Student : {row[0]}
Date    : {row[1]}
Status  : {row[2]}
----------------------
""")

# =========================
# FILTER BY DATE
# =========================
def filter_by_date():

    date = input("Enter Date (YYYY-MM-DD): ")

    cursor.execute("""
    SELECT students.name,
           attendance.date,
           attendance.status
    FROM attendance
    JOIN students
    ON attendance.student_id = students.id
    WHERE DATE(attendance.date) = DATE(?)
    """, (date,))

    records = cursor.fetchall()

    print("\n===== FILTERED BY DATE =====")

    for row in records:
        print(f"""
Student : {row[0]}
Date    : {row[1]}
Status  : {row[2]}
----------------------
""")

# =========================
# MENU
# =========================
while True:

    print("""
===== ATTENDANCE TRACKER =====

1. Add Student
2. Record Attendance
3. View Attendance
4. Filter by Student
5. Filter by Date
6. Exit
""")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        record_attendance()

    elif choice == "3":
        view_attendance()

    elif choice == "4":
        filter_by_student()

    elif choice == "5":
        filter_by_date()

    elif choice == "6":
        print("Program Ended.")
        break

    else:
        print("Invalid choice!\n")

conn.close()