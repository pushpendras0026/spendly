import sqlite3
import os
from datetime import datetime, timedelta
import bcrypt

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'expenses.db')


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    return conn


def init_db():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            category TEXT,
            amount REAL NOT NULL,
            date TEXT NOT NULL,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()


def seed_db():
    conn = get_db()
    cursor = conn.cursor()

    # Insert categories
    categories = ['Bills', 'Food', 'Health', 'Transport']
    for category in categories:
        cursor.execute('INSERT OR IGNORE INTO categories (name) VALUES (?)', (category,))

    # Insert demo user with hashed password
    password_hash = bcrypt.hashpw('password'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    cursor.execute(
        'INSERT OR IGNORE INTO users (username, email, password_hash) VALUES (?, ?, ?)',
        ('demo', 'demo@example.com', password_hash)
    )

    # Get the demo user ID
    cursor.execute('SELECT id FROM users WHERE username = ?', ('demo',))
    user = cursor.fetchone()
    if user:
        user_id = user['id']

        # Insert sample expenses
        today = datetime.now()
        expenses = [
            (user_id, 'Bills', 5000.00, (today - timedelta(days=3)).strftime('%Y-%m-%d'), 'Electricity bill'),
            (user_id, 'Food', 450.50, (today - timedelta(days=2)).strftime('%Y-%m-%d'), 'Lunch at cafe'),
            (user_id, 'Transport', 250.00, (today - timedelta(days=2)).strftime('%Y-%m-%d'), 'Bus pass'),
            (user_id, 'Health', 1200.00, (today - timedelta(days=1)).strftime('%Y-%m-%d'), 'Doctor visit'),
            (user_id, 'Food', 300.00, today.strftime('%Y-%m-%d'), 'Groceries'),
            (user_id, 'Bills', 2000.00, today.strftime('%Y-%m-%d'), 'Internet bill'),
            (user_id, 'Transport', 50.00, today.strftime('%Y-%m-%d'), 'Taxi ride'),
        ]

        for user_id_val, category, amount, date, description in expenses:
            cursor.execute(
                '''INSERT OR IGNORE INTO expenses
                   (user_id, category, amount, date, description)
                   VALUES (?, ?, ?, ?, ?)''',
                (user_id_val, category, amount, date, description)
            )

    conn.commit()
    conn.close()
