import sqlite3

from config import DATABASE_NAME


# ==========================================
# Initialize Database
# ==========================================

def initialize_database():

    conn = sqlite3.connect(
        DATABASE_NAME
    )

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tracking (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        vehicle_id TEXT NOT NULL,

        timestamp TEXT NOT NULL,

        latitude REAL NOT NULL,

        longitude REAL NOT NULL,

        speed REAL NOT NULL,

        alert TEXT NOT NULL

    )
    """)

    conn.commit()

    conn.close()

    print("Database initialized successfully")


# ==========================================
# Insert Tracking Record
# ==========================================

def insert_tracking_data(
        vehicle_id,
        timestamp,
        latitude,
        longitude,
        speed,
        alert):

    conn = sqlite3.connect(
        DATABASE_NAME
    )

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO tracking (

        vehicle_id,
        timestamp,
        latitude,
        longitude,
        speed,
        alert

    )

    VALUES (?, ?, ?, ?, ?, ?)

    """,
    (
        vehicle_id,
        timestamp,
        latitude,
        longitude,
        speed,
        alert
    ))

    conn.commit()

    conn.close()


# ==========================================
# Get All Records
# ==========================================

def get_all_tracking_data():

    conn = sqlite3.connect(
        DATABASE_NAME
    )

    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM tracking
    ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


# ==========================================
# Get Latest Vehicle Location
# ==========================================

def get_latest_location():

    conn = sqlite3.connect(
        DATABASE_NAME
    )

    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM tracking
    ORDER BY id DESC
    LIMIT 1
    """)

    row = cursor.fetchone()

    conn.close()

    return row


# ==========================================
# Count Records
# ==========================================

def count_records():

    conn = sqlite3.connect(
        DATABASE_NAME
    )

    cursor = conn.cursor()

    cursor.execute("""
    SELECT COUNT(*)
    FROM tracking
    """)

    count = cursor.fetchone()[0]

    conn.close()

    return count