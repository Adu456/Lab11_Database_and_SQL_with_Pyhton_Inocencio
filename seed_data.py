import sqlite3

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

students = [
    ("Juan Dela Cruz",),
    ("Maria Santos",),
    ("Jose Reyes",),
    ("Ana Cruz",),
    ("Mark Lopez",),
    ("Liza Garcia",),
    ("Kevin Ramos",),
    ("Paolo Dizon",),
    ("Sarah Lim",),
    ("John Perez",)
]

courses = [
    ("ECE101",),
    ("CS102",),
    ("IT103",),
    ("MATH104",),
    ("ENG105",)
]

cursor.executemany("INSERT INTO students(full_name) VALUES (?)", students)
cursor.executemany("INSERT INTO courses(course_name) VALUES (?)", courses)

conn.commit()
conn.close()