
import sqlite3
import csv
from pathlib import Path
from datetime import datetime

data_folder = Path(__file__).resolve().parent / "data"
data_folder.mkdir(exist_ok=True)

db_path = data_folder / "system_logs.db"


def initialize_database():
    with sqlite3.connect(db_path) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS system_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                cpu REAL,
                ram REAL,
                disk REAL,
                download REAL,
                upload REAL
            )
        """)


def save_log(cpu, ram, disk, download, upload):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with sqlite3.connect(db_path) as connection:
        connection.execute("""
            INSERT INTO system_logs
            (timestamp, cpu, ram, disk, download, upload)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (timestamp, cpu, ram, disk, download, upload))


def get_logs():
    with sqlite3.connect(db_path) as connection:
        cursor = connection.execute("""
            SELECT timestamp, cpu, ram, disk, download, upload
            FROM system_logs
            ORDER BY id DESC
        """)

        return cursor.fetchall()


def export_csv(filename):
    logs = get_logs()

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Timestamp",
            "CPU (%)",
            "RAM (%)",
            "Disk (%)",
            "Download (Mbps)",
            "Upload (Mbps)"
        ])

        writer.writerows(logs)


if __name__ == "__main__":
    initialize_database()
    print("Database created successfully")
