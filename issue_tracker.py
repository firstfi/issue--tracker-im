from sqlite3 import connect

connection = connect("issue_tracker.db")

sql = """
CREATE TABLE IF NOT EXISTS issue (
    issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    description TEXT,
    due_date DATE,
    priority INTEGER
);
"""

cursor = connection.execute(sql)
connection.commit()

def add_issue(name, description, due_date, priority):
    sql = f"INSERT INTO issue (name, description, due_date, priority) VALUES ('{name}', '{description}', '{due_date}', {priority});"

    cursor = connection.execute(sql)
    connection.commit()

add_issue(
    name="Staubsaugen",
    description="Putze die Wohnung",
    due_date="2026-07-30",
    priority=1
)

cursor = connection.execute("SELECT * FROM issue;")
cursor.fetchall()

[(1, 'Einkaufen', 'Kaufe Eier und Milch', '2026-04-23', 1),
 (2, 'Einkaufen', 'Kaufe Eier und Milch', '2026-04-23', 1),
 (3, 'Einkaufen', 'Kaufe Eier und Milch', '2026-04-23', 1),
 (4, 'Einkaufen', 'Kaufe Eier und Milch', '2026-04-23', 1),
 (5, 'Staubsaugen', 'Kaufe Eier und Milch', '2026-04-23', 1),
 (6, 'Staubsaugen', 'Putze die Wohnung', '2026-07-30', 1)]

