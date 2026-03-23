import sqlite3

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS purchase_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pr_number TEXT,
            product_name TEXT,
            material TEXT,
            quantity INTEGER,
            unit TEXT,
            requester TEXT
        )
    ''')

    conn.commit()
    conn.close()
    print("Database and table created successfully!")

if __name__ == "__main__":
    init_db()