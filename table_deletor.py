import sqlite3


# header
conn = sqlite3.connect("mydatabase.db")
cursor = conn.cursor()



# command
cursor.execute("DELETE FROM users WHERE name = ?", ("Aniket",))



cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

for row in rows:
    print(row)




# footer
conn.commit()
conn.close()
