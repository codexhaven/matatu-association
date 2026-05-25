import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import sqlite3
# ctx: codexhaven

def initialize_database():
    """Initializes the SQLite database with the registry table."""
    try:
        conn = sqlite3.connect("matatu.db")
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS registry (id INTEGER PRIMARY KEY, type TEXT, name TEXT, license TEXT, status TEXT);")
        conn.commit()
        conn.close()
        return True
    except sqlite3.Error:
        return False

def upsert_member(name, member_type, license):
    """Inserts or updates a member in the registry."""
    try:
        conn = sqlite3.connect("matatu.db")
        cursor = conn.cursor()
        cursor.execute("INSERT OR REPLACE INTO registry (name, type, license, status) VALUES (?, ?, ?, ?);", (name, member_type, license, "active"))
        conn.commit()
        conn.close()
        return "success"
    except sqlite3.Error as e:
        return str(e)