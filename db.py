# Importing psycopg2
import psycopg2

# Connect to db
def get_connection():
    return psycopg2.connect(
        dbname = "school_db",
        user = "postgres",
        password = "chris1234",
        host = "localhost"

    )

# Fetching all students

def fetch_students():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM student ORDER BY student_id;")
    rows = cur.fetchall()
 
    conn.close
    cur.close
 
    return rows

# Search for students
def search_student(name):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM student WHERE student_name LIKE %s",('%' + name + '%',))
    rows = cur.fetchall()
    conn.close()
    return rows

# Add students

def add_student(name,department_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO student (student_name, department_id) VALUES (%s,%s);", (name,department_id))
    conn.commit()
    cur.close()
    conn.close()
