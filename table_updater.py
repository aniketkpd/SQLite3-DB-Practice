import sqlite3


# header
conn = sqlite3.connect("mydatabase.db")
cursor = conn.cursor()



# command
cursor.execute("UPDATE users SET age = ? WHERE name = ?", (999, "Ashutosh"))


cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

for row in rows:
    print(row)

# footer
conn.commit()
conn.close()
