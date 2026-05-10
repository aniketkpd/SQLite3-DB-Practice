import sqlite3


# header
conn = sqlite3.connect("mydatabase.db")
cursor = conn.cursor()



# command
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Aniket", 22))

cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Ashutosh", 12))

cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("rahul", 10))

cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("yadav", 9))



cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

for row in rows:
    print(row)




# footer
conn.commit()
conn.close()
