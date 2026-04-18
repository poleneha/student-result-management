# 🎓 Student Result Management System

A Python-based desktop application to manage student records, add marks, calculate grades, and generate result cards — using SQLite database.

---

## ✨ Features

- ➕ Add new students with name, roll number and class
- 📝 Add subject-wise marks for each student
- 📊 Auto-calculate total, percentage and grade
- 📋 View formatted result card for any student
- 👥 View list of all students
- 🗑️ Delete student records
- 💾 Data stored permanently using SQLite database

---

## 🏆 Grade System

| Percentage | Grade |
|---|---|
| 90% and above | A+ |
| 80% – 89% | A |
| 70% – 79% | B+ |
| 60% – 69% | B |
| 50% – 59% | C |
| 40% – 49% | D |
| Below 40% | F |

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.x | Core programming language |
| SQLite3 | Database (built into Python) |
| CRUD Operations | Create, Read, Update, Delete records |

---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/poleneha/student-result-management.git
cd student-result-management
```

### 2. Run the application
```bash
python student_result.py
```

No extra installation needed — SQLite3 comes built into Python! ✅

---

## 💻 Demo

```
=============================================
   🎓 Student Result Management System
=============================================
  1. Add New Student
  2. Add Marks
  3. View Result
  4. View All Students
  5. Delete Student
  6. Exit
=============================================

=============================================
  RESULT CARD
=============================================
  Name       : Neha Pole
  Roll No    : BCA001
  Class      : BCA-2
---------------------------------------------
  Subject         Marks    Max
---------------------------------------------
  Maths              85    100
  Science            78    100
  English            92    100
  Computer           95    100
  Hindi              80    100
---------------------------------------------
  Total             430    500
  Percentage : 86.00%
  Grade      : A
=============================================
```

---

## 📁 Project Structure

```
student-result-management/
│
├── student_result.py     # Main application
├── student_results.db    # Auto-created database
└── README.md             # Documentation
```

---

## 👩‍💻 Author

**Neha Pole**  
BCA Student | AI Engineer Certified  
📧 nehapole72@gmail.com  
🔗 github.com/poleneha
