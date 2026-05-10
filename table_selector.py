import sqlite3

# Create (or connect to) a database file
conn = sqlite3.connect("mydatabase.db")

# Create a cursor to execute SQL commands
cursor = conn.cursor()



cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

# print(rows)

for row in rows:
    print(row)




conn.commit()  # Save changes
conn.close()    #Close connection

