import sqlite3

# Create database connection
conn = sqlite3.connect("patients.db")

# Create cursor
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    dob TEXT,
    glucose REAL,
    cholesterol REAL,
    haemoglobin REAL,
    prediction TEXT
)
""")

# Save changes
conn.commit()

print("Database Created Successfully!")

# Close connection
conn.close()