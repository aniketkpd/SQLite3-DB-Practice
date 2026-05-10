# Contains crud operation for each table


import sqlite3

def connect_db():
    return sqlite3.connect("finance.db")

# USERS TABLE

def create_user(email, password):
    conn = connect_db()
    c = conn.cursor()
    c.execute("INSERT INTO users (email, password) VALUES (?, ?)", (email, password))
    conn.commit()
    conn.close()

def get_user(uid):
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE uid = ?", (uid,))
    user = c.fetchone()
    conn.close()
    return user

def update_user(uid, email, password):
    conn = connect_db()
    c = conn.cursor()
    c.execute("UPDATE users SET email = ?, password = ? WHERE uid = ?", (email, password, uid))
    conn.commit()
    conn.close()

def delete_user(uid):
    conn = connect_db()
    c = conn.cursor()
    c.execute("DELETE FROM users WHERE uid = ?", (uid,))
    conn.commit()
    conn.close()







# PROFILES TABLE

def create_profile(uid, name, phone, about, dob, profile_photo):
    conn = connect_db()
    c = conn.cursor()
    c.execute("INSERT INTO profiles (uid, name, phone, about, dob, profile_photo) VALUES (?, ?, ?, ?, ?, ?)",
              (uid, name, phone, about, dob, profile_photo))
    conn.commit()
    conn.close()

def get_profile(uid):
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT * FROM profiles WHERE uid = ?", (uid,))
    profile = c.fetchone()
    conn.close()
    return profile

def update_profile(uid, name, phone, about, dob, profile_photo):
    conn = connect_db()
    c = conn.cursor()
    c.execute("UPDATE profiles SET name = ?, phone = ?, about = ?, dob = ?, profile_photo = ? WHERE uid = ?",
              (name, phone, about, dob, profile_photo, uid))
    conn.commit()
    conn.close()

def delete_profile(uid):
    conn = connect_db()
    c = conn.cursor()
    c.execute("DELETE FROM profiles WHERE uid = ?", (uid,))
    conn.commit()
    conn.close()










# CATEGORIES TABLE

def create_category(uid, name, description, type, is_base=0):
    conn = connect_db()
    c = conn.cursor()
    c.execute("INSERT INTO categories (uid, name, description, type, is_base) VALUES (?, ?, ?, ?, ?)",
              (uid, name, description, type, is_base))
    conn.commit()
    conn.close()

def get_categories(uid):
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT * FROM categories WHERE uid = ?", (uid,))
    categories = c.fetchall()
    conn.close()
    return categories

def update_category(cid, uid, name, description, type):
    conn = connect_db()
    c = conn.cursor()
    c.execute("UPDATE categories SET name = ?, description = ?, type = ? WHERE cid = ? AND uid = ?",
              (name, description, type, cid, uid))
    conn.commit()
    conn.close()

def delete_category(cid, uid):
    conn = connect_db()
    c = conn.cursor()
    c.execute("DELETE FROM categories WHERE cid = ? AND uid = ?", (cid, uid))
    conn.commit()
    conn.close()











# TRANSACTIONS TABLE

def create_transaction(uid, cid, date, type, amount, description, payment_method):
    conn = connect_db()
    c = conn.cursor()
    c.execute("INSERT INTO transactions (uid, cid, date, type, amount, description, payment_method) VALUES (?, ?, ?, ?, ?, ?, ?)",
              (uid, cid, date, type, amount, description, payment_method))
    conn.commit()
    conn.close()

def get_transactions(uid):
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT * FROM transactions WHERE uid = ?", (uid,))
    transactions = c.fetchall()
    conn.close()
    return transactions

def update_transaction(tid, uid, cid, date, type, amount, description, payment_method):
    conn = connect_db()
    c = conn.cursor()
    c.execute("UPDATE transactions SET cid = ?, date = ?, type = ?, amount = ?, description = ?, payment_method = ? WHERE tid = ? AND uid = ?",
              (cid, date, type, amount, description, payment_method, tid, uid))
    conn.commit()
    conn.close()

def delete_transaction(tid, uid):
    conn = connect_db()
    c = conn.cursor()
    c.execute("DELETE FROM transactions WHERE tid = ? AND uid = ?", (tid, uid))
    conn.commit()
    conn.close()











# BUDGET TABLE

def create_budget(uid, cid, amount, start_date, end_date):
    conn = connect_db()
    c = conn.cursor()
    c.execute("INSERT INTO budget (uid, cid, amount, start_date, end_date) VALUES (?, ?, ?, ?, ?)",
              (uid, cid, amount, start_date, end_date))
    conn.commit()
    conn.close()

def get_budgets(uid):
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT * FROM budget WHERE uid = ?", (uid,))
    budgets = c.fetchall()
    conn.close()
    return budgets

def update_budget(bid, uid, cid, amount, start_date, end_date):
    conn = connect_db()
    c = conn.cursor()
    c.execute("UPDATE budget SET cid = ?, amount = ?, start_date = ?, end_date = ? WHERE bid = ? AND uid = ?",
              (cid, amount, start_date, end_date, bid, uid))
    conn.commit()
    conn.close()

def delete_budget(bid, uid):
    conn = connect_db()
    c = conn.cursor()
    c.execute("DELETE FROM budget WHERE bid = ? AND uid = ?", (bid, uid))
    conn.commit()
    conn.close()










# NOTIFICATIONS TABLE

def create_notification(uid, message, type):
    conn = connect_db()
    c = conn.cursor()
    c.execute("INSERT INTO notifications (uid, message, type) VALUES (?, ?, ?)",
              (uid, message, type))
    conn.commit()
    conn.close()

def get_notifications(uid):
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT * FROM notifications WHERE uid = ?", (uid,))
    notifications = c.fetchall()
    conn.close()
    return notifications

def delete_notification(nid, uid):
    conn = connect_db()
    c = conn.cursor()
    c.execute("DELETE FROM notifications WHERE nid = ? AND uid = ?", (nid, uid))
    conn.commit()
    conn.close()











