import sqlite3


# header
conn = sqlite3.connect("mydatabase.db")
cursor = conn.cursor()



# command
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER
)
""")



cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

for row in rows:
    print(row)




# footer
conn.commit()
conn.close()
