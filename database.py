
import sys
import os
import sqlite3

# ctx: codexhaven

def initialize_database():
    """Initializes the SQLite database with the registry table. Returns True if successful, False otherwise."""
    db_path = "matatu.db"
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS registry (id INTEGER PRIMARY KEY, type TEXT, name TEXT, license TEXT, status TEXT);")
        conn.commit()
        conn.close()
        return True
    except sqlite3.Error:
        return False

def upsert_member(name, member_type, license_num):
    """Inserts or updates a member in the registry. Validates inputs are non-empty. Returns success or error message."""
    if not name or not member_type or not license_num:
        return "error: all fields name, member_type, and license_num must be non-empty strings"

    db_path = "matatu.db"
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("INSERT OR REPLACE INTO registry (name, type, license, status) VALUES (?, ?, ?, ?);", (str(name), str(member_type), str(license_num), "active"))
        conn.commit()
        conn.close()
        return "success"
    except sqlite3.Error as e:
        return str(e)