import sqlite3

conn = sqlite3.connect('prices.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    area REAL,
    bedrooms INTEGER,
    bathrooms INTEGER,
    age INTEGER,
    garage INTEGER,
    predicted_price REAL
)
''')

conn.commit()
conn.close()

print("Database created successfully")