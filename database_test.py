# Step 1: Import sqlite3
import sqlite3

# Step 2: Connect/Create database
conn = sqlite3.connect("students.db")

# Step 3: Create cursor
cursor = conn.cursor()

# Step 4: Confirmation
print("Connected to students.db")

# Extra: check object types
print(type(conn))
print(type(cursor))

# Close connection
conn.close()