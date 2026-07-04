import sqlite3

from validation import get_positive_integer, get_non_empty_string, get_valid_cgpa
            
def add_student():
    conn = None

    try:
        conn = sqlite3.connect("student.db")
        cursor = conn.cursor()

        student_id = get_positive_integer("Enter Student ID: ")
        name = get_non_empty_string("Enter Student Name: ")
        age = get_positive_integer("Enter Age: ")
        branch = get_non_empty_string("Enter Branch: ")
        cgpa = get_valid_cgpa("Enter CGPA: ")

        cursor.execute(
            "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
            (student_id, name, age, branch, cgpa)
        )

        conn.commit()
        print("Student added successfully!")

    except sqlite3.IntegrityError:
        print("Student ID already exists.")

    except Exception as e:
        print("Error:", e)

    finally:
        if conn:
            conn.close()
import sqlite3

def view_students():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if not students:
        print("No student records found.")
    else:
        print("-" * 65)
        print(f"{'ID':<8}{'Name':<20}{'Age':<8}{'Branch':<15}{'CGPA':<8}")
        print("-" * 65)

        for student in students:
            print(f"{student[0]:<8}{student[1]:<20}{student[2]:<8}{student[3]:<15}{student[4]:<8}")

        print("-" * 65)

    conn.close()

def search_student():
    conn = None

    try:
        conn = sqlite3.connect("student.db")
        cursor = conn.cursor()

        student_id = get_positive_integer("Enter Student ID: ")

        cursor.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        )

        student = cursor.fetchone()

        if student is None:
            print("\nStudent not found.")
            return

        print("\nStudent Details")
        print("-" * 35)
        print(f"ID      : {student[0]}")
        print(f"Name    : {student[1]}")
        print(f"Age     : {student[2]}")
        print(f"Branch  : {student[3]}")
        print(f"CGPA    : {student[4]}")
        print("-" * 35)

    except Exception as e:
        print("Error:", e)

    finally:
        if conn:
            conn.close()

def update_student():
    conn = None

    try:
        conn = sqlite3.connect("student.db")
        cursor = conn.cursor()

        # Get Student ID
        student_id = get_positive_integer("Enter Student ID to update: ")

        # Check if student exists
        cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        student = cursor.fetchone()

        if student is None:
            print("Student not found.")
            return

        print("\nCurrent Student Details")
        print("-" * 35)
        print(f"ID      : {student[0]}")
        print(f"Name    : {student[1]}")
        print(f"Age     : {student[2]}")
        print(f"Branch  : {student[3]}")
        print(f"CGPA    : {student[4]}")
        print("-" * 35)

        # Get new details
        name = get_non_empty_string("Enter New Name: ")
        age = get_positive_integer("Enter New Age: ")
        branch = get_non_empty_string("Enter New Branch: ")
        cgpa = get_valid_cgpa("Enter New CGPA: ")

        # Update record
        cursor.execute("""
            UPDATE students
            SET name = ?, age = ?, branch = ?, cgpa = ?
            WHERE id = ?
        """, (name, age, branch, cgpa, student_id))

        conn.commit()

        print("Student updated successfully!")

    except Exception as e:
        print("Error:", e)

    finally:
        if conn:
            conn.close()

def delete_student():
    conn = None

    try:
        conn = sqlite3.connect("student.db")
        cursor = conn.cursor()

        # Get Student ID
        student_id = get_positive_integer("Enter Student ID to delete: ")

        # Check if student exists
        cursor.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        )

        student = cursor.fetchone()

        if student is None:
            print("Student not found.")
            return

        # Display student details
        print("\nStudent Details")
        print("-" * 35)
        print(f"ID      : {student[0]}")
        print(f"Name    : {student[1]}")
        print(f"Age     : {student[2]}")
        print(f"Branch  : {student[3]}")
        print(f"CGPA    : {student[4]}")
        print("-" * 35)

        # Confirmation
        choice = input("Are you sure you want to delete this student? (Y/N): ").strip().upper()

        if choice != "Y":
            print("Deletion cancelled.")
            return

        # Delete student
        cursor.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

        conn.commit()

        print("Student deleted successfully!")

    except Exception as e:
        print("Error:", e)

    finally:
        if conn:
            conn.close()