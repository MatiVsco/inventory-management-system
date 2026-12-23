import sqlite3

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "inventory management.db"

connection = sqlite3.connect(DB_PATH)

connection = sqlite3.connect(DB_PATH)

connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()
