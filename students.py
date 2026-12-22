
from database import connect_db


# Register a student
def add_student(name, department, phone):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students (name, department, phone)
        VALUES (?, ?, ?)
    """, (name, department, phone))

    conn.commit()
    conn.close()

    print("Student registered successfully!")


# View all students
def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()
    return students

def search_student(keyword):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM students
        WHERE name LIKE ? OR department LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%"))

    students = cursor.fetchall()

    conn.close()
    return students

def update_student(student_id, name, department, phone):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET name = ?, department = ?, phone = ?
        WHERE student_id = ?
    """, (name, department, phone, student_id))

    conn.commit()
    updated = cursor.rowcount
    conn.close()

    return updated > 0

def delete_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM students
        WHERE student_id = ?
    """, (student_id,))

    conn.commit()
    deleted = cursor.rowcount
    conn.close()

    return deleted > 0
