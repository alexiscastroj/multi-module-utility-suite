import sqlite3
import os
import hashlib

def init_db():
    conn = sqlite3.connect("project_users.db")
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS url_shortening (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url_long TEXT,
            url_short TEXT
            )
    ''')
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS sms_email (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message_type TEXT,
            recipient TEXT,
            subject TEXT,
            body TEXT
            )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        salt TEXT NOT NULL,
        password_hash TEXT NOT NULL
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS fake_profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT,
                phone TEXT,
                issue_date TEXT,
                expiry_date TEXT,
                address TEXT,
                job_title TEXT,
                company TEXT,
                dob TEXT,
                blood_type TEXT,
                nationality TEXT,
                serial_no TEXT
                )
        ''')
    conn.commit()
    conn.close()
    print("Database file initialized and checked successfully.")

def create_account(user_name, user_pass):
    connection = sqlite3.connect("project_users.db")
    cursor = connection.cursor()
    generated_salt = os.urandom(16).hex()
    combined = generated_salt + user_pass
    encoded = combined.encode('utf-8')
    scrambled_hash = hashlib.sha256(encoded).hexdigest()
    try:
        cursor.execute("INSERT INTO users (username, salt, password_hash) VALUES (?, ?, ?)", (user_name, generated_salt, scrambled_hash))
        connection.commit()
        connection.close()
        return True
    except sqlite3.IntegrityError:
        connection.close()
        return False

def check_user_credentials(user_name, user_pass):
    connection = sqlite3.connect("project_users.db")
    cursor = connection.cursor()
    cursor.execute("SELECT salt, password_hash FROM users WHERE username = ?", (user_name,))
    row = cursor.fetchone()
    connection.close()
    if row is None:
        return False
    db_salt = row[0]
    stored_hash = row[1]
    login_combined = db_salt + user_pass
    encoded_login = login_combined.encode('utf-8')
    calculated_hash = hashlib.sha256(encoded_login).hexdigest()
    if stored_hash == calculated_hash:
        return True
    else:
        return False

#FAKE DATA
def save_profile(name, email, phone, issue_date, expiry_date, address, job_title, company, dob, blood_type, nationality, serial_no):
    conn = sqlite3.connect("project_users.db")
    cursor = conn.cursor()
    cursor.execute('''
    INSERT INTO fake_profiles (
        name, email, phone, issue_date, expiry_date, address, job_title, company, dob, blood_type, nationality, serial_no
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (name, email, phone, issue_date, expiry_date, address, job_title, company, dob, blood_type, nationality, serial_no))
    conn.commit()
    conn.close()

def fetch_all_profiles():
    conn = sqlite3.connect("project_users.db")
    cursor = conn.cursor()
    cursor.execute('''
    SELECT * FROM fake_profiles 
    ORDER BY id DESC
    ''')
    records = cursor.fetchall()
    conn.close()
    return records

#URL SHORTENER
def save_url(url_long, url_short):
    conn = sqlite3.connect("project_users.db")
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO url_shortening (url_long, url_short) VALUES (?, ?)''', (url_long, url_short))
    conn.commit()
    conn.close()

def fetch_all_url():
    conn = sqlite3.connect("project_users.db")
    cursor = conn.cursor()
    cursor.execute('''
    SELECT * FROM url_shortening 
    ORDER BY id DESC
    ''')
    records = cursor.fetchall()
    conn.close()
    return records

#SMS AND EMAIL
def save_message(message_type, recipient, subject, body):
    conn = sqlite3.connect("project_users.db")
    cursor = conn.cursor()
    cursor.execute('''
    INSERT INTO sms_email (message_type, recipient, subject, body) VALUES (?, ?, ?, ?)
    ''', (message_type, recipient, subject, body))
    conn.commit()
    conn.close()

def fetch_all_message():
    conn = sqlite3.connect("project_users.db")
    cursor = conn.cursor()
    cursor.execute('''
    SELECT * FROM sms_email 
    ORDER BY id DESC
    ''')
    records = cursor.fetchall()
    conn.close()
    return records