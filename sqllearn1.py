import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("""
CREATE TABLE Users (
    id INT PRIMARY KEY,
    email VARCHAR(100) NOT NULL,
    status VARCHAR(20) DEFAULT 'ACTIVE'
);
""")

# Insert sample rows (status uses the default when omitted)
cur.execute("INSERT INTO Users (id, email) VALUES (1, 'anil@example.com')")
cur.execute("INSERT INTO Users VALUES (2, 'priya@example.com', 'INACTIVE')")
cur.execute("UPDATE users SET status = 'BLOCKED' WHERE id = 1")
cur.execute("DELETE FROM users WHERE email = 'anil@example.com'")
conn.commit()

# Check the result
cur.execute("SELECT * FROM Users")
for row in cur.fetchall():
    print(row)

conn.close()
