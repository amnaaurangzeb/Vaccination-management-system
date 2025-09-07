import sqlite3
import bcrypt

def signup(username, password, role):
    conn = sqlite3.connect('vacc.db')
    c = conn.cursor()
    pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    try:
        c.execute('INSERT INTO users (username, password, role) VALUES (?, ?, ?)', (username, pw, role))
        conn.commit()
    except:
        return False
    finally:
        conn.close()
    return True

def login(username, password):
    conn = sqlite3.connect('vacc.db')
    c = conn.cursor()
    c.execute('SELECT id, password, role FROM users WHERE username=?', (username,))
    row = c.fetchone()
    conn.close()
    if row and bcrypt.checkpw(password.encode(), row[1]):
        return {'id': row[0], 'role': row[2]}
    return None
