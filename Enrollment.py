import sqlite3

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

def enroll_student(student_id, course_id):
    try:
        cursor.execute("""
            INSERT INTO enrollments(student_id, course_id)
            VALUES (?, ?)
        """, (student_id, course_id))
        conn.commit()
        print("Enrollment successful!")
    except sqlite3.IntegrityError:
        print("⚠️ Duplicate enrollment detected!")

def list_student_courses(student_id):
    cursor.execute("""
        SELECT courses.course_name
        FROM enrollments
        JOIN courses ON enrollments.course_id = courses.course_id
        WHERE enrollments.student_id = ?
    """, (student_id,))
    print(cursor.fetchall())

def list_course_students(course_id):
    cursor.execute("""
        SELECT students.full_name
        FROM enrollments
        JOIN students ON enrollments.student_id = students.id
        WHERE enrollments.course_id = ?
    """, (course_id,))
    print(cursor.fetchall())