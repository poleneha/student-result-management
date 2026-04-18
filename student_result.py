import sqlite3
import os
from datetime import datetime

# ── DATABASE SETUP ─────────────────────────────────────
DB_NAME = "student_results.db"

def create_database():
    """Create database and tables if they don't exist."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_number TEXT UNIQUE NOT NULL,
            class TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_number TEXT NOT NULL,
            subject TEXT NOT NULL,
            marks INTEGER NOT NULL,
            max_marks INTEGER DEFAULT 100,
            FOREIGN KEY (roll_number) REFERENCES students (roll_number)
        )
    ''')
    conn.commit()
    conn.close()

# ── GRADE CALCULATOR ────────────────────────────────────
def calculate_grade(percentage):
    if percentage >= 90: return "A+"
    elif percentage >= 80: return "A"
    elif percentage >= 70: return "B+"
    elif percentage >= 60: return "B"
    elif percentage >= 50: return "C"
    elif percentage >= 40: return "D"
    else: return "F"

# ── ADD STUDENT ─────────────────────────────────────────
def add_student():
    print("\n── Add New Student ──")
    name = input("Enter student name: ").strip()
    roll = input("Enter roll number: ").strip()
    cls  = input("Enter class (e.g. BCA-2): ").strip()

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO students (name, roll_number, class) VALUES (?, ?, ?)", (name, roll, cls))
        conn.commit()
        print(f"\n✅ Student '{name}' added successfully!")
    except sqlite3.IntegrityError:
        print(f"\n❌ Roll number '{roll}' already exists!")
    finally:
        conn.close()

# ── ADD MARKS ───────────────────────────────────────────
def add_marks():
    print("\n── Add Marks ──")
    roll = input("Enter roll number: ").strip()

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    student = cursor.execute("SELECT name FROM students WHERE roll_number=?", (roll,)).fetchone()

    if not student:
        print(f"\n❌ No student found with roll number '{roll}'")
        conn.close()
        return

    print(f"\nAdding marks for: {student[0]}")
    subjects = ["Maths", "Science", "English", "Computer", "Hindi"]

    for subject in subjects:
        while True:
            try:
                marks = int(input(f"  Enter marks for {subject} (out of 100): "))
                if 0 <= marks <= 100:
                    cursor.execute("INSERT INTO results (roll_number, subject, marks) VALUES (?, ?, ?)", (roll, subject, marks))
                    break
                else:
                    print("  ⚠️  Please enter marks between 0 and 100")
            except ValueError:
                print("  ⚠️  Please enter a valid number")

    conn.commit()
    conn.close()
    print("\n✅ Marks added successfully!")

# ── VIEW RESULT ─────────────────────────────────────────
def view_result():
    print("\n── View Student Result ──")
    roll = input("Enter roll number: ").strip()

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    student = cursor.execute("SELECT name, class FROM students WHERE roll_number=?", (roll,)).fetchone()
    if not student:
        print(f"\n❌ No student found with roll number '{roll}'")
        conn.close()
        return

    results = cursor.execute("SELECT subject, marks, max_marks FROM results WHERE roll_number=?", (roll,)).fetchall()
    conn.close()

    if not results:
        print("\n⚠️  No marks found for this student.")
        return

    total = sum(r[1] for r in results)
    max_total = sum(r[2] for r in results)
    percentage = (total / max_total) * 100
    grade = calculate_grade(percentage)

    print("\n" + "="*45)
    print(f"  RESULT CARD")
    print("="*45)
    print(f"  Name       : {student[0]}")
    print(f"  Roll No    : {roll}")
    print(f"  Class      : {student[1]}")
    print("-"*45)
    print(f"  {'Subject':<15} {'Marks':>8} {'Max':>6}")
    print("-"*45)
    for subject, marks, max_marks in results:
        print(f"  {subject:<15} {marks:>8} {max_marks:>6}")
    print("-"*45)
    print(f"  {'Total':<15} {total:>8} {max_total:>6}")
    print(f"  Percentage : {percentage:.2f}%")
    print(f"  Grade      : {grade}")
    print("="*45)

# ── VIEW ALL STUDENTS ────────────────────────────────────
def view_all_students():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    students = cursor.execute("SELECT name, roll_number, class FROM students ORDER BY name").fetchall()
    conn.close()

    if not students:
        print("\n⚠️  No students found.")
        return

    print("\n── All Students ──")
    print(f"{'Name':<20} {'Roll No':<12} {'Class'}")
    print("-"*40)
    for name, roll, cls in students:
        print(f"{name:<20} {roll:<12} {cls}")
    print(f"\nTotal students: {len(students)}")

# ── DELETE STUDENT ───────────────────────────────────────
def delete_student():
    print("\n── Delete Student ──")
    roll = input("Enter roll number to delete: ").strip()

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    student = cursor.execute("SELECT name FROM students WHERE roll_number=?", (roll,)).fetchone()

    if not student:
        print(f"\n❌ No student found with roll number '{roll}'")
        conn.close()
        return

    confirm = input(f"Are you sure you want to delete '{student[0]}'? (yes/no): ").strip().lower()
    if confirm == "yes":
        cursor.execute("DELETE FROM results WHERE roll_number=?", (roll,))
        cursor.execute("DELETE FROM students WHERE roll_number=?", (roll,))
        conn.commit()
        print(f"\n✅ Student '{student[0]}' deleted successfully!")
    else:
        print("\n❌ Deletion cancelled.")
    conn.close()

# ── MAIN MENU ────────────────────────────────────────────
def main():
    create_database()
    while True:
        print("\n" + "="*45)
        print("   🎓 Student Result Management System")
        print("="*45)
        print("  1. Add New Student")
        print("  2. Add Marks")
        print("  3. View Result")
        print("  4. View All Students")
        print("  5. Delete Student")
        print("  6. Exit")
        print("="*45)

        choice = input("  Enter your choice (1-6): ").strip()

        if choice == "1":   add_student()
        elif choice == "2": add_marks()
        elif choice == "3": view_result()
        elif choice == "4": view_all_students()
        elif choice == "5": delete_student()
        elif choice == "6":
            print("\n👋 Goodbye!")
            break
        else:
            print("\n⚠️  Invalid choice. Please enter 1-6.")

if __name__ == "__main__":
    main()
