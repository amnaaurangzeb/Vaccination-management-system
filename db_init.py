import sqlite3

conn = sqlite3.connect('vacc.db')
c = conn.cursor()

# Create tables
c.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT, role TEXT)')
c.execute('CREATE TABLE IF NOT EXISTS children (id INTEGER PRIMARY KEY, parent_id INTEGER, name TEXT, dob TEXT)')
c.execute('CREATE TABLE IF NOT EXISTS vaccines (id INTEGER PRIMARY KEY, name TEXT, min_age_months INTEGER, max_age_years INTEGER)')
c.execute('CREATE TABLE IF NOT EXISTS records (id INTEGER PRIMARY KEY, child_id INTEGER, vaccine_id INTEGER, date TEXT)')

# Pre-populate vaccines (up to 15 if needed)
vaccines = [
    ('Polio', 0, 5),
    ('Hepatitis B', 0, 5),
    ('DTP', 2, 6),
    ('MMR', 12, 8),
    ('Chickenpox', 12, 8),
    ('Hepatitis A', 12, 8),
    ('Varicella', 12, 8),
    ('Pneumococcal', 2, 5),
    ('Influenza', 6, 15),
    ('Rotavirus', 2, 0),  # max_age_years=0 means only early dose
    ('HPV', 120, 15),     # starts at 10 years
    ('Meningococcal', 120, 15),
    ('Tetanus Booster', 120, 15),
    ('COVID-19', 144, 18),
    ('IPV Booster', 60, 10)
]
c.executemany('INSERT OR IGNORE INTO vaccines (name, min_age_months, max_age_years) VALUES (?, ?, ?)', vaccines)
c.execute('CREATE TABLE IF NOT EXISTS appointments (id INTEGER PRIMARY KEY, child_id INTEGER, vaccine_id INTEGER, date TEXT)')

conn.commit()
conn.close()
print('Database initialized.')
