
# Mess Management System (SQLite)

import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

# -----------------------
# Tables
# -----------------------
cur.execute("""CREATE TABLE students(
student_id INTEGER PRIMARY KEY,
name TEXT,
room_no INTEGER
)""")

cur.execute("""CREATE TABLE meals(
meal_id INTEGER PRIMARY KEY,
meal_date TEXT,
meal_type TEXT
)""")

cur.execute("""CREATE TABLE attendance(
student_id INTEGER,
meal_id INTEGER,
status TEXT,
FOREIGN KEY(student_id) REFERENCES students(student_id),
FOREIGN KEY(meal_id) REFERENCES meals(meal_id)
)""")

cur.execute("""CREATE TABLE payments(
payment_id INTEGER PRIMARY KEY,
student_id INTEGER,
amount REAL,
payment_date TEXT,
FOREIGN KEY(student_id) REFERENCES students(student_id)
)""")

# -----------------------
# Sample Data
# -----------------------
cur.executemany("INSERT INTO students VALUES(?,?,?)",[
(1,"Amit",101),
(2,"Priya",102),
(3,"Rahul",103)
])

cur.executemany("INSERT INTO meals VALUES(?,?,?)",[
(1,"2026-06-01","Breakfast"),
(2,"2026-06-01","Lunch"),
(3,"2026-06-01","Dinner")
])

cur.executemany("INSERT INTO attendance VALUES(?,?,?)",[
(1,1,"Present"),
(1,2,"Present"),
(2,1,"Absent"),
(2,2,"Present"),
(3,3,"Present")
])

cur.executemany("INSERT INTO payments VALUES(?,?,?,?)",[
(1,1,3000,"2026-06-01"),
(2,2,3000,"2026-06-02"),
(3,3,2500,"2026-06-03")
])

conn.commit()

queries = [
("1. All students","SELECT * FROM students;"),
("2. All meals","SELECT * FROM meals;"),
("3. Attendance","SELECT * FROM attendance;"),
("4. Payments","SELECT * FROM payments;"),
("5. Students with payments","SELECT s.name,p.amount FROM students s JOIN payments p ON s.student_id=p.student_id;"),
("6. Total payment","SELECT SUM(amount) FROM payments;"),
("7. Average payment","SELECT AVG(amount) FROM payments;"),
("8. Meal attendance","SELECT meal_id,COUNT(*) FROM attendance WHERE status='Present' GROUP BY meal_id;"),
("9. Students absent","SELECT s.name FROM students s JOIN attendance a ON s.student_id=a.student_id WHERE a.status='Absent';"),
("10. Highest payment","SELECT MAX(amount) FROM payments;"),
("11. Lowest payment","SELECT MIN(amount) FROM payments;"),
("12. Total meals","SELECT COUNT(*) FROM meals;"),
("13. Students without payment","SELECT name FROM students WHERE student_id NOT IN (SELECT student_id FROM payments);"),
("14. Payments > 2500","SELECT * FROM payments WHERE amount>2500;"),
("15. Attendance per student","SELECT student_id,COUNT(*) FROM attendance GROUP BY student_id;")
]

for title,q in queries:
    print(f"\n{title}")
    cur.execute(q)
    for row in cur.fetchall():
        print(row)

print("\nOptimization Queries")
print("--------------------")
print("CREATE INDEX idx_payment_student ON payments(student_id);")
print("CREATE INDEX idx_attendance_student ON attendance(student_id);")
print("CREATE INDEX idx_meal_date ON meals(meal_date);")

conn.close()
