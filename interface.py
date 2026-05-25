import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import sqlite3
import subprocess

# ctx: codexhaven

def list_active_members():
    """Retrieves and returns a list of active members in CSV format: Name,License."""
    db_path = "matatu.db"
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name, license FROM registry WHERE status = 'active';")
        rows = cursor.fetchall()
        conn.close()
        
        output = []
        for row in rows:
            output.append(str(row[0]) + "," + str(row[1]))
        return "\n".join(output)
    except sqlite3.Error as e:
        return "error: database read failed - " + str(e)

def broadcast_update(message):
    """Broadcasts a message to the portal via HTTP POST."""
    if not message or not isinstance(message, str) or not message.strip():
        return "error: message cannot be empty"
        
    url = "https://api.matatu-portal.example/broadcast"
    
    try:
        result = subprocess.run(
            ["curl", "-s", "-X", "POST", url, "-d", "msg=" + message],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        return "error: broadcast failed with exit code " + str(e.returncode)
    except Exception as e:
        return "error: " + str(e)