import sqlite3

def add_child(parent_id, name, dob):
    conn = sqlite3.connect('vacc.db'); c = conn.cursor()
    c.execute('INSERT INTO children (parent_id, name, dob) VALUES (?, ?, ?)', (parent_id, name, dob))
    conn.commit(); conn.close()

def get_children(parent_id):
    conn = sqlite3.connect('vacc.db'); c = conn.cursor()
    c.execute('SELECT id, name, dob FROM children WHERE parent_id=?', (parent_id,))
    children = c.fetchall(); conn.close()
    return children

def get_vaccines():
    conn = sqlite3.connect('vacc.db'); c = conn.cursor()
    c.execute('SELECT id, name, min_age_months, max_age_years FROM vaccines')
    rows = c.fetchall(); conn.close()
    return rows

def record_vaccine(child_id, vaccine_id, date):
    conn = sqlite3.connect('vacc.db'); c = conn.cursor()
    c.execute('INSERT INTO records (child_id, vaccine_id, date) VALUES (?, ?, ?)', (child_id, vaccine_id, date))
    conn.commit(); conn.close()

def get_records(child_id):
    conn = sqlite3.connect('vacc.db'); c = conn.cursor()
    c.execute('SELECT vaccine_id, date FROM records WHERE child_id=?', (child_id,))
    rows = c.fetchall(); conn.close()
    return rows

def get_child(child_id):
    conn = sqlite3.connect('vacc.db'); c = conn.cursor()
    c.execute('SELECT id, parent_id, name, dob FROM children WHERE id=?', (child_id,))
    child = c.fetchone(); conn.close()
    return child

def book_appointment(child_id, vaccine_id, date):
    conn = sqlite3.connect('vacc.db')
    c = conn.cursor()
    c.execute('INSERT INTO appointments (child_id, vaccine_id, date) VALUES (?, ?, ?)', (child_id, vaccine_id, date))
    conn.commit()
    conn.close()

def get_appointments(child_id):
    conn = sqlite3.connect('vacc.db')
    c = conn.cursor()
    c.execute('SELECT vaccine_id, date FROM appointments WHERE child_id=?', (child_id,))
    rows = c.fetchall()
    conn.close()
    return rows
