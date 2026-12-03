import sqlite3

def create_table():
    # Connects to (or creates) database.db in your project folder
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    # Creates a sample 'users' table if it does not exist yet
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()
    print("Table 'users' created successfully in database.db!")

if __name__ == '__main__':
    create_table()