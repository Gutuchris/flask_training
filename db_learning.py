# importing psycopg2

import psycopg2

# Connection to your database

conn = psycopg2.connect(
    dbname = "school_db",
    user = "postgres",
    password = "chris1234",
    host = "localhost"

)

print("Your database has been connected✅")


# Create a cursor

cur = conn.cursor()

# 1.Creation Of a Table
# cur.execute(""" 
# CREATE TABLE IF NOT EXISTS results (
#         result_id SERIAL PRIMARY KEY,
#         student_name varchar(255),
#         grade varchar(255)
#             )

# """)

# This makes your sql commands to be applied in the database 
# conn.commit()



# 2. Inserting Data in one row

# cur.execute("INSERT INTO results (student_name,grade) VALUES (%s,%s)", ("Mary Kerubo","A") )

# 3. Inserting Data in multiple rows

# data = [
# ("John Mwangi", "B+"),
# ("Grace Atieno", "A-"),
# ("Kevin Otieno", "C"),
# ("Linda Wanjiku", "B"),
# ("Peter Njoroge", "A+"),
# ("Faith Chebet", "B-"),
# ("Brian Kiptoo", "C+"),
# ("Mercy Nyambura", "D"),
# ("Daniel Ouma", "A")
# ]



# cur.executemany("INSERT INTO results (student_name,grade) VALUES (%s,%s)", data)

# conn.commit()
# print("Multiple data added successfully!")


# # 4.Fetching Data

# cur.execute("SELECT * FROM student")

# rows = cur.fetchall()

# for row in rows:
#     print(row)


# 5.Deleting Data

# cur.execute("DELETE FROM results WHERE student_name = %s", ("Brian Kiptoo",))

# conn.commit()
# print("Student has been deleted successfully!")


# cur.execute("SELECT * FROM results")

# rows = cur.fetchall()

# for row in rows:
#   print(row)



# Find out how you update data using the Update word in sql


#6.Updating data
# cur.execute("UPDATE teacher SET name = %s WHERE teacher_id = %s ", ("Mary Kerubo",2))

# conn.commit()
# print("Name updated successfully!")

cur.execute("SELECT * FROM teacher")

rows = cur.fetchall()

for row in rows: 
 print(row)


# Close your cursor
cur.close()
# Close your connection
conn.close()


