import sqlite3
from contextlib import contextmanager

DBName = 'budget.db'

def create_connection():
    conn = sqlite3.connect(DBName)
    conn.row_factory = sqlite3.Row
    return conn

# Context manager for database connection
@contextmanager
def connection_context():
    conn = create_connection()
    try:
        yield conn
    finally:
        conn.close()

#Create necessary tables
def create_tables():
    with connection_context() as conn:
        cursor = conn.cursor()

        # Create users table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            balance DECIMAL DEFAULT (ABS(RANDOM() % 10000 + 1))
        )
        ''')

        # Create categories table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT
            )
        ''')

        # Create expenses table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount DECIMAL NOT NULL,
                description TEXT,
                date DATE NOT NULL,
                category_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                    
                FOREIGN KEY (category_id) REFERENCES categories(id),
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        ''')

        conn.commit()
        print("Tables created successfully.")