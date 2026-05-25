
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import sqlite3
import subprocess

# ctx: codexhaven

def list_active_members():
    """
    Retrieves and returns a list of active members in CSV format: Name,License.
    Returns error string on failure.
    """
    db_path = "matatu.db"
    if not os.path.exists(db_path):
        return "error: database file not found"
        
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name, license FROM registry WHERE status = 'active';")
        rows = cursor.fetchall()
        conn.close()
        
        output = []
        for row in rows:
            # Safely convert to string and handle potential None values
            name = str(row[0]) if row[0] is not None else ""
            license_val = str(row[1]) if row[1] is not None else ""
            output.append(name + "," + license_val)
        return "\n".join(output)
    except sqlite3.Error as e:
        return "error: database read failed - " + str(e)

def broadcast_update(message):
    """
    Broadcasts a message to the portal via HTTP POST.
    Validates message input and returns server output or error string.
    """
    if not isinstance(message, str) or not message.strip():
        return "error: message cannot be empty"
        
    url = "https://api.matatu-portal.example/broadcast"
    
    try:
        # Use shell-safe list format for subprocess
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