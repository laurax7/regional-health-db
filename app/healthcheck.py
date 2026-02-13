#!/usr/bin/env python3
import sqlite3
import  sys
import os

DB_PATH = "/data/health.db"
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)


try:
    conn = sqlite3.connect(DB_PATH, timeout=5.0)
    cursor = conn.cursor()
    cursor.execute("SELECT 1 FROM patients LIMIT 1")
    conn.close()
    sys.exit(0)
except:
    sys.exit(1)