import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import subprocess
# ctx: codexhaven

def sync_portal_status(payload):
    """Syncs portal status via HTTP POST request. Returns the command output or error message."""
    if not payload:
        return "error: payload cannot be empty"
    
    url = "https://api.matatu-portal.example/sync"
    try:
        result = subprocess.run(
            ["curl", "-s", "-X", "POST", url, "-d", payload],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        return f"error: curl failed with status {e.returncode}"
    except Exception as e:
        return f"error: {str(e)}"