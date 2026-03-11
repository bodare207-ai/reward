import sqlite3

def init_db():
    conn = sqlite3.connect('users_data.db', check_same_thread=False)
    c = conn.cursor()
    # Create a table for users if it doesn't exist
    c.execute('''CREATE TABLE IF NOT EXISTS users 
                 (username TEXT PRIMARY KEY, balance REAL)''')
    conn.commit()
    return conn

def update_balance(username, amount, conn):
    c = conn.cursor()
    c.execute("INSERT OR IGNORE INTO users (username, balance) VALUES (?, 0)", (username,))
    c.execute("UPDATE users SET balance = balance + ? WHERE username = ?", (amount, username))
    conn.commit()