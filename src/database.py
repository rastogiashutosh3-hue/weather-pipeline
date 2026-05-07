import sqlite3

class DatabaseManager:

    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()

    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT,
            temperature REAL,
            humidity INTEGER,
            pressure INTEGER,
            rainfall REAL,
            weather TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.conn.commit()

    def insert_weather(self, data):

        self.cursor.execute("""
        INSERT INTO weather(city, temperature, humidity, pressure, rainfall, weather)
        VALUES (?, ?, ?, ?, ?, ?)
        """, data)

        self.conn.commit()

    def fetch_all(self):

        self.cursor.execute("SELECT * FROM weather")

        return self.cursor.fetchall()

    def close(self):
        self.conn.close()