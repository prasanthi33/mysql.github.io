import mysql.connector
from mysql.connector import Error

# ----------------------------------------
# Create MySQL Connection
# ----------------------------------------
def create_connection(host, user, password, database=None):
    try:
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        if conn.is_connected():
            print("✅ Connected to MySQL")
            return conn
    except Error as e:
        print("❌ MySQL Connection Error:", e)
        return None


# ----------------------------------------
# Create Database
# ----------------------------------------
def create_database(conn):
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS schoolDB")
    print("✅ Database schoolDB ready")


# ----------------------------------------
# Create Tables
# ----------------------------------------
def create_tables(conn):
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Students (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            age INT,
            grade VARCHAR(10)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Classes (
            class_id INT AUTO_INCREMENT PRIMARY KEY,
            student_id INT,
            subject VARCHAR(50),
            score INT,
            FOREIGN KEY (student_id) REFERENCES Students(id)
        )
    """)

    conn.commit()
    print("✅ Tables created")


# ----------------------------------------
# Reset Tables
# ----------------------------------------
def reset_tables(conn):
    cursor = conn.cursor()
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
    cursor.execute("TRUNCATE TABLE Classes")
    cursor.execute("TRUNCATE TABLE Students")
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
    conn.commit()
    print("✅ Tables reset")


# ----------------------------------------
# Insert Data
# ----------------------------------------
def insert_data(conn):
    cursor = conn.cursor()

    students = [
        ("Aruna", 19, "9th"),
        ("Gowrieswari", 22, "10th"),
        ("Kavitha", 21, "8th"),
        ("Sowmya", 19, "9th")
    ]

    cursor.executemany(
        "INSERT INTO Students (name, age, grade) VALUES (%s, %s, %s)",
        students
    )

    cursor.execute("SELECT id, name FROM Students")
    student_ids = {name: sid for sid, name in cursor.fetchall()}

    classes = [
        (student_ids["Aruna"], "Math", 85),
        (student_ids["Aruna"], "Science", 90),
        (student_ids["Gowrieswari"], "Math", 78),
        (student_ids["Gowrieswari"], "Science", 88),
        (student_ids["Kavitha"], "Math", 92),
        (student_ids["Kavitha"], "Science", 81),
        (student_ids["Sowmya"], "Math", 75),
        (student_ids["Sowmya"], "Science", 89)
    ]

    cursor.executemany(
        "INSERT INTO Classes (student_id, subject, score) VALUES (%s, %s, %s)",
        classes
    )

    conn.commit()
    print("✅ Data inserted")


# ----------------------------------------
# Display Data
# ----------------------------------------
def display_data(conn):
    cursor = conn.cursor()

    print("\n--- STUDENTS TABLE ---")
    cursor.execute("SELECT * FROM Students")
    for row in cursor.fetchall():
        print(row)

    print("\n--- STUDENT SCORES (JOIN) ---")
    cursor.execute("""
        SELECT s.name, c.subject, c.score
        FROM Students s
        JOIN Classes c ON s.id = c.student_id
    """)
    for row in cursor.fetchall():
        print(row)


# ----------------------------------------
# Update & Delete
# ----------------------------------------
def update_and_delete(conn):
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE Students SET grade=%s WHERE name=%s",
        ("10th", "Aruna")
    )

    cursor.execute("""
        DELETE FROM Classes
        WHERE student_id IN (
            SELECT id FROM Students WHERE name=%s
        )
    """, ("Sowmya",))

    cursor.execute(
        "DELETE FROM Students WHERE name=%s",
        ("Sowmya",)
    )

    conn.commit()
    print("✅ Updated & Deleted records")


# ----------------------------------------
# MAIN PROGRAM
# ----------------------------------------
if __name__ == "__main__":
    print("\n===== PYTHON DBMS PROGRAM STARTED =====\n")

    # 🔐 CHANGE PASSWORD HERE
    PASSWORD = "root"   # <-- put correct password

    server = create_connection("localhost", "root", PASSWORD)

    if server is None:
        print("❌ Cannot connect to MySQL. Check username/password.")
        exit()

    create_database(server)
    server.close()

    db = create_connection("localhost", "root", PASSWORD, "schoolDB")

    if db is None:
        print("❌ Cannot connect to schoolDB.")
        exit()

    create_tables(db)
    reset_tables(db)
    insert_data(db)
    display_data(db)
    update_and_delete(db)
    display_data(db)

    db.close()
    print("\n===== PYTHON DBMS PROGRAM ENDED =====\n")
