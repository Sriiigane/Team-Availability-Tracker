import sqlite3

conn = sqlite3.connect("team.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS team(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    role TEXT,
    available INTEGER DEFAULT 1
)
""")

members = [

("SRINITHI S","Senior Developer",1),
("SANKARI S","UI/UX Designer",0),
("GANESH S","Project Manager",1),
("PARKAVI S","Marketing Lead",0),
("SIVAGURU N","Backend Engineer",1),
("ABIRAMI R","QA Engineer",1)

]

cursor.executemany(
"""
INSERT INTO team(name,role,available)
VALUES(?,?,?)
""",
members
)

conn.commit()
conn.close()

print("Database Created")
